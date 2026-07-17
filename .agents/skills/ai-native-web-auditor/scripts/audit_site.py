#!/usr/bin/env python3
"""Deterministic first-pass audit for AI-native web readiness.

This script intentionally uses only Python standard library modules so it can run
inside most agent sandboxes. It does not replace a full browser, Search Console,
server-log, or manual content audit. It provides evidence for common issues.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import deque
from dataclasses import dataclass, field, asdict
from datetime import date, datetime, timezone
from html.parser import HTMLParser
from typing import Any, Dict, Iterable, List, Optional, Tuple

USER_AGENT = "ai-native-web-auditor/0.1 (+https://github.com/)"


@dataclass
class Finding:
    severity: str
    module: str
    page: str
    finding: str
    impact: str
    fix: str
    evidence: List[str] = field(default_factory=list)
    failure_stage: str = ""


@dataclass
class PageAudit:
    url: str
    status: Optional[int] = None
    final_url: Optional[str] = None
    content_type: Optional[str] = None
    title: str = ""
    meta_description: str = ""
    meta_robots: str = ""
    canonical: str = ""
    lang: str = ""
    viewport: str = ""
    h1: List[str] = field(default_factory=list)
    headings: Dict[str, List[str]] = field(default_factory=dict)
    links_internal: int = 0
    links_external: int = 0
    images: int = 0
    images_missing_alt: int = 0
    json_ld_count: int = 0
    json_ld_valid_count: int = 0
    json_ld_types: List[str] = field(default_factory=list)
    job_posting_count: int = 0
    forms: int = 0
    inputs: int = 0
    inputs_without_label_or_name: int = 0
    findings: List[Finding] = field(default_factory=list)


class BasicHTMLParser(HTMLParser):
    def __init__(self, base_url: str):
        super().__init__(convert_charrefs=True)
        self.base_url = base_url
        self.title_parts: List[str] = []
        self.in_title = False
        self.current_heading: Optional[str] = None
        self.heading_text: List[str] = []
        self.headings: Dict[str, List[str]] = {f"h{i}": [] for i in range(1, 7)}
        self.meta: Dict[str, str] = {}
        self.canonical = ""
        self.lang = ""
        self.links: List[str] = []
        self.images = 0
        self.images_missing_alt = 0
        self.json_ld_blocks: List[str] = []
        self.in_json_ld = False
        self.current_json_ld: List[str] = []
        self.forms = 0
        self.inputs = []
        self.labels_for = set()
        self.current_label_for: Optional[str] = None
        self.buttons = 0
        self.viewport = ""

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]):
        attrs_dict = {k.lower(): (v or "") for k, v in attrs}
        tag = tag.lower()
        if tag == "html":
            self.lang = attrs_dict.get("lang", "")
        elif tag == "title":
            self.in_title = True
        elif tag == "meta":
            name = attrs_dict.get("name", "").lower()
            prop = attrs_dict.get("property", "").lower()
            content = attrs_dict.get("content", "")
            if name:
                self.meta[name] = content
            if prop:
                self.meta[prop] = content
            if name == "viewport":
                self.viewport = content
        elif tag == "link":
            rel = attrs_dict.get("rel", "").lower()
            href = attrs_dict.get("href", "")
            if "canonical" in rel and href:
                self.canonical = urllib.parse.urljoin(self.base_url, href)
        elif tag in self.headings:
            self.current_heading = tag
            self.heading_text = []
        elif tag == "a":
            href = attrs_dict.get("href", "")
            if href and not href.startswith(("#", "mailto:", "tel:", "javascript:")):
                self.links.append(urllib.parse.urljoin(self.base_url, href))
        elif tag == "img":
            self.images += 1
            if "alt" not in attrs_dict:
                self.images_missing_alt += 1
        elif tag == "script":
            script_type = attrs_dict.get("type", "").lower()
            if script_type == "application/ld+json":
                self.in_json_ld = True
                self.current_json_ld = []
        elif tag == "form":
            self.forms += 1
        elif tag in ("input", "textarea", "select"):
            self.inputs.append({
                "tag": tag,
                "id": attrs_dict.get("id", ""),
                "name": attrs_dict.get("name", ""),
                "type": attrs_dict.get("type", ""),
                "aria-label": attrs_dict.get("aria-label", ""),
                "aria-labelledby": attrs_dict.get("aria-labelledby", ""),
            })
        elif tag == "label":
            label_for = attrs_dict.get("for", "")
            if label_for:
                self.labels_for.add(label_for)
        elif tag == "button":
            self.buttons += 1

    def handle_endtag(self, tag: str):
        tag = tag.lower()
        if tag == "title":
            self.in_title = False
        elif tag == self.current_heading:
            text = normalize_space("".join(self.heading_text))
            if text:
                self.headings[self.current_heading].append(text)
            self.current_heading = None
            self.heading_text = []
        elif tag == "script" and self.in_json_ld:
            self.json_ld_blocks.append("".join(self.current_json_ld).strip())
            self.in_json_ld = False
            self.current_json_ld = []

    def handle_data(self, data: str):
        if self.in_title:
            self.title_parts.append(data)
        if self.current_heading:
            self.heading_text.append(data)
        if self.in_json_ld:
            self.current_json_ld.append(data)

    @property
    def title(self) -> str:
        return normalize_space("".join(self.title_parts))


def normalize_space(value: str) -> str:
    return re.sub(r"\s+", " ", value or "").strip()


def same_site(url: str, root_url: str) -> bool:
    u = urllib.parse.urlparse(url)
    r = urllib.parse.urlparse(root_url)
    return u.netloc.lower() == r.netloc.lower()


def clean_url(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    parsed = parsed._replace(fragment="")
    return urllib.parse.urlunparse(parsed)


def fetch(url: str, timeout: int = 15) -> Tuple[Optional[int], str, Dict[str, str], str, Optional[str]]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            status = getattr(resp, "status", None)
            final_url = resp.geturl()
            headers = {k.lower(): v for k, v in resp.headers.items()}
            charset = resp.headers.get_content_charset() or "utf-8"
            raw = resp.read(2_000_000)
            text = raw.decode(charset, errors="replace")
            return status, final_url, headers, text, None
    except urllib.error.HTTPError as e:
        try:
            body = e.read(200_000).decode("utf-8", errors="replace")
        except Exception:
            body = ""
        return e.code, url, {k.lower(): v for k, v in e.headers.items()}, body, str(e)
    except Exception as e:
        return None, url, {}, "", str(e)


def flatten_json_ld(value: Any) -> List[Dict[str, Any]]:
    nodes: List[Dict[str, Any]] = []
    if isinstance(value, list):
        for item in value:
            nodes.extend(flatten_json_ld(item))
    elif isinstance(value, dict):
        nodes.append(value)
        graph = value.get("@graph")
        if isinstance(graph, list):
            for item in graph:
                nodes.extend(flatten_json_ld(item))
    return nodes


def parse_json_ld(blocks: Iterable[str]) -> Tuple[int, List[Dict[str, Any]]]:
    valid = 0
    nodes: List[Dict[str, Any]] = []
    for block in blocks:
        if not block:
            continue
        try:
            value = json.loads(block)
            valid += 1
            nodes.extend(flatten_json_ld(value))
        except Exception:
            # Some sites include multiple objects separated by comments or invalid trailing data.
            pass
    return valid, nodes


def schema_types(nodes: Iterable[Dict[str, Any]]) -> List[str]:
    found = set()
    for node in nodes:
        value = node.get("@type")
        values = value if isinstance(value, list) else [value]
        for item in values:
            if isinstance(item, str) and item:
                found.add(item.rstrip("/").rsplit("/", 1)[-1])
    return sorted(found)


def nodes_of_type(nodes: Iterable[Dict[str, Any]], schema_type: str) -> List[Dict[str, Any]]:
    matches = []
    for node in nodes:
        value = node.get("@type")
        values = value if isinstance(value, list) else [value]
        normalized = {
            item.rstrip("/").rsplit("/", 1)[-1]
            for item in values
            if isinstance(item, str)
        }
        if schema_type in normalized:
            matches.append(node)
    return matches


FAILURE_STAGE_BY_MODULE = {
    "crawl-index": "discovery",
    "technical-seo": "access",
    "seo": "understanding",
    "aio-llmo": "selection",
    "structured-data": "understanding",
    "crawler-governance": "access",
    "agent-ready": "not-applicable",
    "accessibility": "not-applicable",
    "performance": "access",
    "measurement": "generation-attribution",
}


def add_finding(
    page: PageAudit,
    severity: str,
    module: str,
    finding: str,
    impact: str,
    fix: str,
    evidence: Optional[List[str]] = None,
    failure_stage: Optional[str] = None,
):
    page.findings.append(Finding(
        severity,
        module,
        page.url,
        finding,
        impact,
        fix,
        evidence or [],
        failure_stage or FAILURE_STAGE_BY_MODULE.get(module, "not-applicable"),
    ))


def valid_through_state(value: Any, today: Optional[date] = None) -> str:
    if not isinstance(value, str) or not value.strip():
        return "invalid"
    raw = value.strip()
    today = today or datetime.now(timezone.utc).date()
    try:
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", raw):
            return "expired" if date.fromisoformat(raw) < today else "current"
        parsed = datetime.fromisoformat(raw.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return "expired" if parsed < datetime.now(timezone.utc) else "current"
    except ValueError:
        return "invalid"


def audit_recruiting_schema(
    page: PageAudit,
    nodes: Iterable[Dict[str, Any]],
    today: Optional[date] = None,
) -> None:
    node_list = list(nodes)
    nodes_by_id = {
        node.get("@id"): node
        for node in node_list
        if isinstance(node.get("@id"), str)
    }
    job_postings = nodes_of_type(node_list, "JobPosting")
    page.job_posting_count = len(job_postings)
    for index, job in enumerate(job_postings, start=1):
        required = ("title", "description", "datePosted", "employmentType", "hiringOrganization")
        missing = [field_name for field_name in required if not job.get(field_name)]
        if not job.get("jobLocation") and not job.get("jobLocationType"):
            missing.append("jobLocation or jobLocationType")
        if missing:
            add_finding(
                page,
                "high",
                "structured-data",
                "JobPosting is missing baseline decision fields",
                "Candidates and search systems may receive an incomplete or ambiguous description of the role.",
                "Add truthful visible job details and matching JobPosting fields, then verify current official eligibility requirements.",
                [f"JobPosting #{index}: {', '.join(missing)}"],
                "understanding",
            )

        organization = job.get("hiringOrganization")
        resolved_organization = organization
        if isinstance(organization, dict) and organization.get("@id"):
            resolved_organization = nodes_by_id.get(organization.get("@id"), organization)
        if organization and (not isinstance(resolved_organization, dict) or not resolved_organization.get("name")):
            add_finding(
                page,
                "high",
                "structured-data",
                "JobPosting hiringOrganization lacks an organization name",
                "The employer identity is not explicit or cannot be reconciled with the visible hiring brand.",
                "Provide a truthful Organization object with the visible employer name and canonical identity link.",
                [f"JobPosting #{index}"],
                "understanding",
            )

        date_posted = job.get("datePosted")
        if date_posted and valid_through_state(date_posted, today=today) == "invalid":
            add_finding(
                page,
                "medium",
                "structured-data",
                "JobPosting datePosted is not a valid ISO date or datetime",
                "The publication date may be ignored or misunderstood.",
                "Use a truthful ISO 8601 date or datetime and keep it consistent with the visible publication date.",
                [f"JobPosting #{index}: datePosted={date_posted}"],
                "understanding",
            )

        valid_through = job.get("validThrough")
        if valid_through:
            state = valid_through_state(valid_through, today=today)
            if state == "expired":
                add_finding(
                    page,
                    "high",
                    "structured-data",
                    "Expired JobPosting remains published",
                    "A closed role may continue to look active to candidates and search systems.",
                    "Confirm the recruiting status, remove or expire the markup and application path, and update feeds, sitemaps, ATS, and external channels.",
                    [f"JobPosting #{index}: validThrough={valid_through}"],
                    "understanding",
                )
            elif state == "invalid":
                add_finding(
                    page,
                    "medium",
                    "structured-data",
                    "JobPosting validThrough is not a valid ISO date or datetime",
                    "The closing date may be ignored or misunderstood.",
                    "Use a truthful ISO 8601 date or datetime and keep it consistent with the visible deadline.",
                    [f"JobPosting #{index}: validThrough={valid_through}"],
                    "understanding",
                )

        if str(job.get("jobLocationType", "")).upper() == "TELECOMMUTE" and not job.get("applicantLocationRequirements"):
            add_finding(
                page,
                "medium",
                "structured-data",
                "Remote JobPosting lacks applicant location requirements",
                "Candidates may not know which countries or regions are eligible for remote work.",
                "Publish the remote-work geography and add matching applicantLocationRequirements when truthful.",
                [f"JobPosting #{index}"],
                "understanding",
            )


def audit_page(url: str, root_url: str, timeout: int, profile: str = "generic") -> Tuple[PageAudit, List[str]]:
    status, final_url, headers, text, error = fetch(url, timeout=timeout)
    page = PageAudit(url=url, status=status, final_url=final_url, content_type=headers.get("content-type", ""))
    discovered_links: List[str] = []

    if error:
        add_finding(page, "critical" if status is None or (status >= 500 if status else True) else "high", "crawl-index", "Fetch failed or returned error", "Search engines and agents may not access this page reliably.", "Fix server, DNS, TLS, WAF, or redirect issues and re-test.", [error], "access")
        return page, discovered_links

    if status and status >= 400:
        add_finding(page, "critical" if status >= 500 else "high", "crawl-index", f"HTTP status {status}", "Important pages with error status cannot perform well in search or agent flows.", "Return 200 for valid pages or redirect intentionally.", [f"status={status}"], "access")

    if "html" not in (page.content_type or "").lower():
        return page, discovered_links

    parser = BasicHTMLParser(final_url or url)
    try:
        parser.feed(text)
    except Exception as e:
        add_finding(page, "medium", "technical-seo", "HTML parsing issue", "Malformed HTML can reduce reliability for crawlers and agents.", "Validate and repair HTML structure.", [str(e)])

    page.title = parser.title
    page.meta_description = parser.meta.get("description", "")
    page.meta_robots = parser.meta.get("robots", "")
    page.canonical = parser.canonical
    page.lang = parser.lang
    page.viewport = parser.viewport
    page.h1 = parser.headings.get("h1", [])
    page.headings = parser.headings
    page.images = parser.images
    page.images_missing_alt = parser.images_missing_alt
    page.json_ld_count = len(parser.json_ld_blocks)
    page.json_ld_valid_count, json_ld_nodes = parse_json_ld(parser.json_ld_blocks)
    page.json_ld_types = schema_types(json_ld_nodes)
    page.forms = parser.forms
    page.inputs = len(parser.inputs)
    page.inputs_without_label_or_name = sum(
        1 for inp in parser.inputs
        if not inp.get("name") or not (inp.get("aria-label") or inp.get("aria-labelledby") or (inp.get("id") and inp.get("id") in parser.labels_for))
    )

    for link in parser.links:
        link_clean = clean_url(link)
        if same_site(link_clean, root_url):
            page.links_internal += 1
            discovered_links.append(link_clean)
        else:
            page.links_external += 1

    if not page.title:
        add_finding(page, "high", "seo", "Missing title element", "Search results and browser tabs may show poor or autogenerated titles.", "Add a unique descriptive <title> for the page.")
    elif len(page.title) > 70:
        add_finding(page, "low", "seo", "Long title element", "Long titles may be truncated or rewritten.", "Keep title concise while preserving page meaning.", [f"title length={len(page.title)}"])

    if not page.meta_description:
        add_finding(page, "medium", "seo", "Missing meta description", "Search snippets may be less compelling or less accurate.", "Add a concise, truthful meta description.")

    if len(page.h1) == 0:
        add_finding(page, "high", "seo", "Missing H1", "The page lacks a clear primary heading for users, crawlers, and LLMs.", "Add one visible primary H1 matching the page intent.")
    elif len(page.h1) > 1:
        add_finding(page, "medium", "seo", "Multiple H1 headings", "Multiple primary headings can blur page intent.", "Use one primary H1 unless the document structure intentionally requires more.", page.h1[:5])

    if not page.canonical:
        add_finding(page, "medium", "crawl-index", "Missing canonical URL", "Duplicate URL signals may be harder to consolidate.", "Add a self-referencing canonical URL unless another canonical target is intentional.", failure_stage="understanding")
    elif page.canonical and not same_site(page.canonical, root_url):
        add_finding(page, "high", "crawl-index", "Canonical points off-site", "Search engines may consolidate this page to another domain.", "Verify this is intentional; otherwise set canonical to the preferred same-site URL.", [page.canonical], "understanding")

    if "noindex" in page.meta_robots.lower():
        add_finding(page, "critical", "crawl-index", "Page has noindex", "The page is explicitly excluded from indexing.", "Remove noindex if the page should appear in search or AI answers.", [page.meta_robots])

    if not page.lang:
        add_finding(page, "low", "technical-seo", "Missing html lang attribute", "Language detection is less explicit for accessibility and crawlers.", "Add a correct lang attribute, such as <html lang=\"ja\">.")

    if not page.viewport:
        add_finding(page, "medium", "technical-seo", "Missing viewport meta tag", "Mobile rendering may be poor.", "Add a responsive viewport meta tag.")

    if page.images_missing_alt > 0:
        add_finding(page, "medium", "accessibility", "Images missing alt attributes", "Assistive technologies and agents may miss image meaning.", "Add useful alt text for informative images and empty alt for decorative images.", [f"missing={page.images_missing_alt} of {page.images}"])

    if page.json_ld_count and page.json_ld_valid_count < page.json_ld_count:
        add_finding(page, "high", "structured-data", "Invalid JSON-LD detected", "Invalid structured data may be ignored.", "Validate JSON-LD and fix syntax errors.", [f"valid={page.json_ld_valid_count} of {page.json_ld_count}"])
    elif page.json_ld_count == 0:
        add_finding(page, "medium", "structured-data", "No JSON-LD detected", "The page may miss entity and rich-result eligibility signals.", "Add truthful schema.org JSON-LD matching visible content where appropriate.")

    if page.forms and page.inputs_without_label_or_name:
        add_finding(page, "high", "agent-ready", "Form inputs lack labels or names", "Users, assistive tech, and agents may fail to understand or submit forms.", "Add labels, input names, types, autocomplete, and accessible validation.", [f"problem inputs={page.inputs_without_label_or_name} of {page.inputs}"])

    if profile == "recruiting":
        audit_recruiting_schema(page, json_ld_nodes)

    return page, discovered_links


def audit_site(start_url: str, max_pages: int, timeout: int, profile: str = "generic") -> Dict:
    start_url = clean_url(start_url)
    parsed = urllib.parse.urlparse(start_url)
    if not parsed.scheme:
        start_url = "https://" + start_url
    root = f"{urllib.parse.urlparse(start_url).scheme}://{urllib.parse.urlparse(start_url).netloc}"

    site_findings: List[Finding] = []
    robots_url = urllib.parse.urljoin(root, "/robots.txt")
    sitemap_url = urllib.parse.urljoin(root, "/sitemap.xml")

    robots_status, _, _, robots_text, robots_error = fetch(robots_url, timeout=timeout)
    sitemap_status, _, _, sitemap_text, sitemap_error = fetch(sitemap_url, timeout=timeout)

    if robots_error or not robots_status or robots_status >= 400:
        site_findings.append(Finding("medium", "crawler-governance", robots_url, "robots.txt not fetchable", "Crawler policy is unclear or unavailable.", "Publish a valid robots.txt or confirm the absence is intentional.", [robots_error or f"status={robots_status}"], "access"))
    else:
        if re.search(r"(?im)^user-agent:\s*(OAI-SearchBot|GPTBot|Google-Extended)", robots_text) is None:
            site_findings.append(Finding("low", "crawler-governance", robots_url, "No explicit AI crawler policy found", "The default wildcard policy may be acceptable, but search-vs-training intent is not documented.", "Decide and document policies for AI search and training crawlers.", [], "access"))
        if re.search(r"(?ims)^user-agent:\s*\*.*?disallow:\s*/\s*$", robots_text):
            site_findings.append(Finding("critical", "crawler-governance", robots_url, "Wildcard robots.txt blocks entire site", "Most compliant crawlers may not crawl the site.", "Remove or narrow the wildcard Disallow if public indexing is desired.", [], "access"))

    if sitemap_error or not sitemap_status or sitemap_status >= 400:
        site_findings.append(Finding("medium", "crawl-index", sitemap_url, "sitemap.xml not fetchable", "Search engines may have less reliable URL discovery.", "Publish sitemap.xml or a sitemap index and reference it in robots.txt.", [sitemap_error or f"status={sitemap_status}"], "discovery"))

    queue = deque([start_url])
    seen = set()
    pages: List[PageAudit] = []

    while queue and len(pages) < max_pages:
        url = queue.popleft()
        if url in seen:
            continue
        seen.add(url)
        page, links = audit_page(url, root, timeout, profile=profile)
        pages.append(page)
        for link in links:
            if link not in seen and len(seen) + len(queue) < max_pages * 3:
                queue.append(link)
        time.sleep(0.05)

    all_findings = site_findings[:]
    for p in pages:
        all_findings.extend(p.findings)

    if profile == "recruiting" and not any(p.job_posting_count for p in pages):
        all_findings.append(Finding(
            "medium",
            "structured-data",
            start_url,
            "No JobPosting detected in the crawled recruiting sample",
            "Active job details may be outside the crawl sample, hosted on another domain, or missing machine-readable job markup.",
            "Inventory active job URLs and ATS/external domains, then validate visible job details and current official JobPosting requirements.",
            [f"pages crawled={len(pages)}"],
            "discovery",
        ))

    score = estimate_score(all_findings)
    return {
        "target": start_url,
        "root": root,
        "profile": profile,
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "limits": {"max_pages": max_pages, "timeout": timeout, "note": "static HTML audit; no browser rendering or Search Console data"},
        "robots": {"url": robots_url, "status": robots_status, "error": robots_error, "has_text": bool(robots_text)},
        "sitemap": {"url": sitemap_url, "status": sitemap_status, "error": sitemap_error, "has_text": bool(sitemap_text)},
        "score_estimate": score,
        "pages": [asdict(p) for p in pages],
        "findings": [asdict(f) for f in all_findings],
    }


def estimate_score(findings: List[Finding]) -> Dict[str, object]:
    score = 1000
    penalties = {"critical": 160, "high": 60, "medium": 25, "low": 8}
    critical = 0
    for f in findings:
        score -= penalties.get(f.severity, 10)
        if f.severity == "critical":
            critical += 1
    score = max(0, min(1000, score))
    if critical:
        readiness = "Critical fail"
    elif score >= 900:
        readiness = "AI-native ready candidate"
    elif score >= 800:
        readiness = "Strong with gaps"
    elif score >= 650:
        readiness = "Needs implementation"
    else:
        readiness = "Not ready"
    return {"score": score, "readiness": readiness, "critical_count": critical}


def to_markdown(result: Dict) -> str:
    lines = []
    lines.append(f"# AI Native Web Audit")
    lines.append("")
    lines.append(f"Target: {result['target']}")
    lines.append(f"Generated: {result['generated_at']}")
    lines.append(f"Profile: `{result.get('profile', 'generic')}`")
    score = result["score_estimate"]
    lines.append(f"Readiness: **{score['readiness']}**")
    lines.append(f"Score estimate: **{score['score']} / 1000**")
    lines.append("")
    lines.append("> Static first-pass audit only. Verify with rendered HTML, Search Console, Bing Webmaster Tools, server logs, and manual review before making final claims.")
    lines.append("")
    lines.append("## Site artifacts")
    lines.append("")
    lines.append(f"- robots.txt: status `{result['robots']['status']}`")
    lines.append(f"- sitemap.xml: status `{result['sitemap']['status']}`")
    lines.append("")
    lines.append("## Findings")
    lines.append("")
    findings = result.get("findings", [])
    if not findings:
        lines.append("No findings detected by the static audit.")
    else:
        severity_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
        for i, f in enumerate(sorted(findings, key=lambda x: (severity_order.get(x['severity'], 9), x['module'], x['page'])), start=1):
            lines.append(f"### {i}. [{f['severity'].upper()}] {f['finding']}")
            lines.append("")
            lines.append(f"- Module: `{f['module']}`")
            lines.append(f"- Failure stage: `{f.get('failure_stage') or 'not-applicable'}`")
            lines.append(f"- Page: `{f['page']}`")
            lines.append(f"- Impact: {f['impact']}")
            lines.append(f"- Fix: {f['fix']}")
            if f.get("evidence"):
                lines.append("- Evidence:")
                for e in f["evidence"]:
                    lines.append(f"  - `{e}`")
            lines.append("")
    lines.append("## Page summaries")
    lines.append("")
    for p in result.get("pages", []):
        lines.append(f"### {p['url']}")
        lines.append("")
        lines.append(f"- Status: `{p['status']}`")
        lines.append(f"- Title: {p['title'] or '(missing)'}")
        lines.append(f"- H1: {', '.join(p['h1']) if p['h1'] else '(missing)'}")
        lines.append(f"- Canonical: {p['canonical'] or '(missing)'}")
        lines.append(f"- JSON-LD: {p['json_ld_valid_count']} valid / {p['json_ld_count']} total")
        lines.append(f"- Schema types: {', '.join(p.get('json_ld_types', [])) or '(none)'}")
        if result.get("profile") == "recruiting":
            lines.append(f"- JobPosting objects: {p.get('job_posting_count', 0)}")
        lines.append(f"- Internal links: {p['links_internal']}; external links: {p['links_external']}")
        lines.append("")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="First-pass AI-native web audit")
    ap.add_argument("url", help="Target URL, e.g. https://example.com")
    ap.add_argument("--max-pages", type=int, default=10, help="Maximum pages to crawl")
    ap.add_argument("--timeout", type=int, default=15, help="HTTP timeout in seconds")
    ap.add_argument("--format", choices=["json", "markdown"], default="markdown")
    ap.add_argument("--profile", choices=["generic", "recruiting"], default="generic", help="Apply optional domain-specific checks")
    ap.add_argument("--out", help="Output file path")
    args = ap.parse_args(argv)

    result = audit_site(args.url, max_pages=args.max_pages, timeout=args.timeout, profile=args.profile)
    output = json.dumps(result, ensure_ascii=False, indent=2) if args.format == "json" else to_markdown(result)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(output)
    else:
        print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
