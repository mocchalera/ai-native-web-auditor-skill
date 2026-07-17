import importlib.util
import json
import sys
import threading
import unittest
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "audit_site.py"
SPEC = importlib.util.spec_from_file_location("audit_site", SCRIPT_PATH)
audit_site = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = audit_site
SPEC.loader.exec_module(audit_site)


class JsonLdTests(unittest.TestCase):
    def test_parse_json_ld_flattens_graph_and_collects_types(self):
        block = json.dumps({
            "@context": "https://schema.org",
            "@graph": [
                {"@type": "Organization", "name": "Example"},
                {"@type": ["WebPage", "CollectionPage"], "name": "Careers"},
            ],
        })

        valid, nodes = audit_site.parse_json_ld([block])

        self.assertEqual(valid, 1)
        self.assertEqual(
            audit_site.schema_types(nodes),
            ["CollectionPage", "Organization", "WebPage"],
        )

    def test_invalid_json_ld_is_not_collected(self):
        valid, nodes = audit_site.parse_json_ld(["{not-json}"])

        self.assertEqual(valid, 0)
        self.assertEqual(nodes, [])


class RecruitingSchemaTests(unittest.TestCase):
    def make_page(self):
        return audit_site.PageAudit(url="https://example.com/careers/jobs/engineer")

    def valid_job(self):
        return {
            "@type": "JobPosting",
            "title": "Software Engineer",
            "description": "Build and operate the product.",
            "datePosted": "2026-07-01",
            "validThrough": "2026-12-31",
            "employmentType": "FULL_TIME",
            "hiringOrganization": {
                "@type": "Organization",
                "name": "Example Inc.",
            },
            "jobLocation": {
                "@type": "Place",
                "address": {
                    "@type": "PostalAddress",
                    "addressCountry": "JP",
                },
            },
        }

    def test_valid_jobposting_has_no_profile_findings(self):
        page = self.make_page()

        audit_site.audit_recruiting_schema(
            page,
            [self.valid_job()],
            today=date(2026, 7, 17),
        )

        self.assertEqual(page.job_posting_count, 1)
        self.assertEqual(page.findings, [])

    def test_missing_fields_and_expired_date_are_reported(self):
        page = self.make_page()
        job = {
            "@type": "JobPosting",
            "title": "Closed role",
            "validThrough": "2026-01-01",
        }

        audit_site.audit_recruiting_schema(
            page,
            [job],
            today=date(2026, 7, 17),
        )

        findings = {finding.finding: finding for finding in page.findings}
        self.assertIn("JobPosting is missing baseline decision fields", findings)
        self.assertIn("Expired JobPosting remains published", findings)
        self.assertEqual(
            findings["Expired JobPosting remains published"].failure_stage,
            "understanding",
        )

    def test_remote_job_requires_location_scope(self):
        page = self.make_page()
        job = self.valid_job()
        job.pop("jobLocation")
        job["jobLocationType"] = "TELECOMMUTE"

        audit_site.audit_recruiting_schema(
            page,
            [job],
            today=date(2026, 7, 17),
        )

        self.assertEqual(
            [finding.finding for finding in page.findings],
            ["Remote JobPosting lacks applicant location requirements"],
        )

    def test_hiring_organization_id_resolves_from_graph(self):
        page = self.make_page()
        job = self.valid_job()
        job["hiringOrganization"] = {"@id": "https://example.com/#org"}
        organization = {
            "@id": "https://example.com/#org",
            "@type": "Organization",
            "name": "Example Inc.",
        }

        audit_site.audit_recruiting_schema(
            page,
            [job, organization],
            today=date(2026, 7, 17),
        )

        self.assertEqual(page.findings, [])

    def test_invalid_date_posted_is_reported(self):
        page = self.make_page()
        job = self.valid_job()
        job["datePosted"] = "July 1st"

        audit_site.audit_recruiting_schema(
            page,
            [job],
            today=date(2026, 7, 17),
        )

        self.assertEqual(
            [finding.finding for finding in page.findings],
            ["JobPosting datePosted is not a valid ISO date or datetime"],
        )


class RecruitingCrawlIntegrationTests(unittest.TestCase):
    def test_recruiting_profile_surfaces_expired_jobposting(self):
        job = {
            "@context": "https://schema.org",
            "@type": "JobPosting",
            "title": "Software Engineer",
            "description": "Build and operate the product.",
            "datePosted": "2025-01-01",
            "validThrough": "2025-12-31",
            "employmentType": "FULL_TIME",
            "hiringOrganization": {
                "@type": "Organization",
                "name": "Example Inc.",
            },
            "jobLocation": {
                "@type": "Place",
                "address": {
                    "@type": "PostalAddress",
                    "addressCountry": "JP",
                },
            },
        }
        html = (
            "<!doctype html><html lang='en'><head>"
            "<title>Software Engineer</title>"
            "<meta name='description' content='Join the engineering team.'>"
            "<meta name='viewport' content='width=device-width, initial-scale=1'>"
            f"<script type='application/ld+json'>{json.dumps(job)}</script>"
            "</head><body><h1>Software Engineer</h1></body></html>"
        )

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                if self.path == "/robots.txt":
                    body = b"User-agent: *\nDisallow:\n"
                    content_type = "text/plain"
                elif self.path == "/sitemap.xml":
                    body = b"<?xml version='1.0'?><urlset></urlset>"
                    content_type = "application/xml"
                else:
                    body = html.encode("utf-8")
                    content_type = "text/html; charset=utf-8"
                self.send_response(200)
                self.send_header("Content-Type", content_type)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, format, *args):
                return

        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            target = f"http://127.0.0.1:{server.server_port}/careers/jobs/engineer"
            result = audit_site.audit_site(
                target,
                max_pages=1,
                timeout=2,
                profile="recruiting",
            )
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)

        self.assertEqual(result["profile"], "recruiting")
        self.assertEqual(result["pages"][0]["json_ld_types"], ["JobPosting"])
        self.assertEqual(result["pages"][0]["job_posting_count"], 1)
        self.assertIn(
            "Expired JobPosting remains published",
            [finding["finding"] for finding in result["findings"]],
        )


if __name__ == "__main__":
    unittest.main()
