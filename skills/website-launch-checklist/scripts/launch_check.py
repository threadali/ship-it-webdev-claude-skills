#!/usr/bin/env python3
"""Website launch check. Python standard library only, nothing to install.

Reads one public page and the files around it, then prints PASS, WARN or FAIL
for the things that most often go wrong on launch day.

Usage:
    python launch_check.py https://example.com
    python launch_check.py https://example.com/pricing --timeout 20

Exit code 0 when nothing failed, 1 when at least one check failed,
2 when the site could not be reached at all.
It only sends plain GET requests. It changes nothing on the site.
"""
import argparse
import gzip
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid
import zlib
from html.parser import HTMLParser

UA = "Mozilla/5.0 (compatible; launch-check/1.0)"
ANALYTICS = [
    ("Google tag", r"googletagmanager\.com|google-analytics\.com|gtag\("),
    ("Plausible", r"plausible\.io"),
    ("Matomo", r"matomo\.(js|php)|_paq\.push"),
    ("Fathom", r"usefathom\.com"),
    ("Microsoft Clarity", r"clarity\.ms"),
    ("Meta Pixel", r"connect\.facebook\.net"),
    ("Segment", r"cdn\.segment\.com"),
    ("PostHog", r"posthog"),
    ("Umami", r"umami"),
    ("Cloudflare Web Analytics", r"cloudflareinsights\.com"),
]
LEFTOVERS = ["lorem ipsum", "localhost", "127.0.0.1", "staging.", "coming soon", "under construction"]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def hop(url, timeout):
    """One request without following redirects. Returns (status, headers, body)."""
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip, deflate", "Accept": "*/*"})
    try:
        resp = OPENER.open(req, timeout=timeout)
    except urllib.error.HTTPError as err:
        resp = err
    except Exception as err:  # DNS, TLS, timeout, refused
        return None, {}, str(err)
    headers = {k.lower(): v for k, v in resp.headers.items()}
    try:
        raw = resp.read(3_000_000)
    except Exception:
        raw = b""
    enc = headers.get("content-encoding", "").lower()
    try:
        if "gzip" in enc:
            raw = gzip.decompress(raw)
        elif "deflate" in enc:
            raw = zlib.decompress(raw)
    except Exception:
        pass
    return resp.getcode(), headers, raw.decode("utf-8", errors="replace")


def follow(url, timeout, limit=8):
    """Follow redirects by hand so the chain can be reported."""
    chain = []
    status, headers, body = None, {}, ""
    for _ in range(limit):
        status, headers, body = hop(url, timeout)
        chain.append((url, status))
        if status in (301, 302, 303, 307, 308) and headers.get("location"):
            url = urllib.parse.urljoin(url, headers["location"])
            continue
        break
    return status, headers, body, url, chain


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self._in_title = False
        self.meta = {}
        self.links = []
        self.lang = None
        self.h1 = 0
        self.images = 0
        self.images_no_alt = 0
        self.resources = []

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key:
                self.meta.setdefault(key, a.get("content", ""))
        elif tag == "link":
            self.links.append((a.get("rel", "").lower(), a.get("href", "")))
            if "stylesheet" in a.get("rel", "").lower():
                self.resources.append(a.get("href", ""))
        elif tag == "h1":
            self.h1 += 1
        elif tag == "img":
            self.images += 1
            if "alt" not in a:
                self.images_no_alt += 1
            self.resources.append(a.get("src", ""))
        elif tag in ("script", "iframe", "source", "video", "audio"):
            if a.get("src"):
                self.resources.append(a["src"])

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def main():
    ap = argparse.ArgumentParser(description="Website launch check. Reads a public page and prints PASS, WARN or FAIL lines.")
    ap.add_argument("url", help="Page to check, for example https://example.com")
    ap.add_argument("--timeout", type=float, default=15, help="Seconds to wait for each request (default 15)")
    args = ap.parse_args()

    url = args.url.strip()
    if not re.match(r"^https?://", url, re.I):
        url = "https://" + url
    parts = urllib.parse.urlsplit(url)
    if not parts.netloc or "." not in parts.netloc:
        print("That does not look like a web address. Give a full address such as https://example.com")
        return 2
    t = args.timeout
    rows = []

    def add(level, label, detail):
        rows.append((level, label, detail))

    status, headers, body, final, chain = follow(url, t)
    if status is None:
        print("Could not reach " + url)
        print("Reason  " + body[:200])
        return 2
    fparts = urllib.parse.urlsplit(final)
    host = fparts.netloc.lower()
    origin = fparts.scheme + "://" + fparts.netloc

    # 1 reachable
    if status == 200:
        add("PASS", "Page loads", "Status 200 at " + final)
    else:
        add("FAIL", "Page loads", "Status %s at %s" % (status, final))

    # 2 https and redirects
    if fparts.scheme == "https":
        add("PASS", "HTTPS", "The page is served over HTTPS")
    else:
        add("FAIL", "HTTPS", "The page ends on plain HTTP")
    hops = len(chain) - 1
    if hops <= 1:
        add("PASS", "Redirect chain", "One redirect before the page" if hops else "No redirects before the page")
    else:
        add("WARN", "Redirect chain", "%d redirects before the page. Point links at the final address" % hops)

    s2, _, _, f2, c2 = follow("http://" + host + "/", t)
    if s2 is None:
        add("WARN", "HTTP to HTTPS", "The plain HTTP address did not answer")
    elif f2.startswith("https://"):
        first = c2[0][1]
        if first in (301, 308):
            add("PASS", "HTTP to HTTPS", "Plain HTTP redirects to HTTPS with a permanent %s" % first)
        else:
            add("WARN", "HTTP to HTTPS", "Plain HTTP redirects with a %s. Use a permanent 301" % first)
    else:
        add("FAIL", "HTTP to HTTPS", "Plain HTTP does not redirect to HTTPS")

    bare = host[4:] if host.startswith("www.") else host
    other = bare if host.startswith("www.") else "www." + host
    if bare.count(".") <= 2:
        s3, _, _, f3, _ = follow(fparts.scheme + "://" + other + "/", t)
        if s3 is None:
            add("WARN", "One address", other + " does not answer. Visitors who type it get an error")
        elif urllib.parse.urlsplit(f3).netloc.lower() == host:
            add("PASS", "One address", other + " redirects to " + host)
        elif s3 == 200:
            add("FAIL", "One address", "Both %s and %s serve the site. Redirect one to the other" % (host, other))
        else:
            add("WARN", "One address", "%s answers with status %s" % (other, s3))

    page = Page()
    try:
        page.feed(body)
    except Exception:
        pass
    low = body.lower()

    # 3 search basics
    title = " ".join(page.title.split())
    if not title:
        add("FAIL", "Title", "The page has no title")
    elif 10 <= len(title) <= 65:
        add("PASS", "Title", '%d characters "%s"' % (len(title), title[:70]))
    else:
        add("WARN", "Title", '%d characters, aim for 10 to 65 "%s"' % (len(title), title[:70]))

    desc = " ".join(page.meta.get("description", "").split())
    if not desc:
        add("WARN", "Meta description", "Missing. Search engines will pick their own text")
    elif 50 <= len(desc) <= 160:
        add("PASS", "Meta description", "%d characters" % len(desc))
    else:
        add("WARN", "Meta description", "%d characters, aim for 50 to 160" % len(desc))

    canon = next((h for r, h in page.links if "canonical" in r.split()), "")
    if not canon:
        add("WARN", "Canonical", "No canonical link on the page")
    else:
        chost = urllib.parse.urlsplit(urllib.parse.urljoin(final, canon)).netloc.lower()
        if chost == host:
            add("PASS", "Canonical", "Points to " + canon)
        else:
            add("FAIL", "Canonical", "Points to another host, %s. Often a leftover staging address" % chost)

    robots_meta = page.meta.get("robots", "").lower() + " " + page.meta.get("googlebot", "").lower()
    xrobots = headers.get("x-robots-tag", "").lower()
    if "noindex" in robots_meta or "noindex" in xrobots:
        add("FAIL", "Open to search", "The page carries noindex, so search engines will drop it")
    else:
        add("PASS", "Open to search", "No noindex in the page or its headers")

    rs, _, rbody = hop(origin + "/robots.txt", t)
    sitemaps = []
    if rs == 200 and "<html" not in rbody.lower()[:500]:
        sitemaps = re.findall(r"(?im)^\s*sitemap:\s*(\S+)", rbody)
        blocked = False
        agent_all = False
        for line in rbody.splitlines():
            line = line.split("#")[0].strip()
            if not line:
                continue
            m = re.match(r"(?i)user-agent:\s*(.+)", line)
            if m:
                agent_all = m.group(1).strip() == "*"
                continue
            if agent_all and re.match(r"(?i)disallow:\s*/\s*$", line):
                blocked = True
        if blocked:
            add("FAIL", "robots.txt", "It blocks the whole site for every crawler (Disallow: /)")
        else:
            add("PASS", "robots.txt", "Found and it does not block the whole site")
    else:
        add("WARN", "robots.txt", "Not found at " + origin + "/robots.txt")

    sm_url = sitemaps[0] if sitemaps else origin + "/sitemap.xml"
    ss, _, sbody = hop(sm_url, t)
    if ss in (301, 302, 307, 308):
        ss, _, sbody, sm_url, _ = follow(sm_url, t)
    if ss == 200 and re.search(r"<(urlset|sitemapindex)", sbody[:2000]):
        count = len(re.findall(r"<loc>", sbody))
        add("PASS", "XML sitemap", "%s lists %d addresses%s" % (sm_url, count, "" if sitemaps else ". Add its address to robots.txt"))
    else:
        add("WARN", "XML sitemap", "No XML sitemap found at " + sm_url)

    ns, _, _, _, _ = follow(origin + "/launch-check-" + uuid.uuid4().hex[:12], t)
    if ns in (404, 410):
        add("PASS", "Missing pages", "A made up address returns %s" % ns)
    elif ns == 200:
        add("FAIL", "Missing pages", "A made up address returns 200. Missing pages must return 404")
    else:
        add("WARN", "Missing pages", "A made up address returns %s" % ns)

    # 4 page basics
    if "viewport" in page.meta:
        add("PASS", "Mobile viewport", "Viewport tag is set")
    else:
        add("FAIL", "Mobile viewport", "No viewport tag, so phones show the desktop layout shrunk down")
    if page.lang:
        add("PASS", "Language", 'The html tag says lang="%s"' % page.lang)
    else:
        add("WARN", "Language", "The html tag has no lang attribute")
    if page.h1 == 1:
        add("PASS", "Main heading", "One h1 on the page")
    else:
        add("WARN", "Main heading", "%d h1 headings on the page, aim for one" % page.h1)
    if page.images_no_alt:
        add("WARN", "Image alt text", "%d of %d images have no alt attribute" % (page.images_no_alt, page.images))
    elif page.images:
        add("PASS", "Image alt text", "All %d images have an alt attribute" % page.images)
    else:
        add("PASS", "Image alt text", "No images on the page")

    icon = any("icon" in r for r, _ in page.links)
    if not icon:
        fs, _, _ = hop(origin + "/favicon.ico", t)
        icon = fs == 200
    add("PASS" if icon else "WARN", "Favicon", "Found" if icon else "No favicon found")

    if page.meta.get("og:title") and page.meta.get("og:image"):
        add("PASS", "Share preview", "og:title and og:image are set")
    else:
        add("WARN", "Share preview", "og:title or og:image is missing, so shared links look bare")

    found = [name for name, pat in ANALYTICS if re.search(pat, body, re.I)]
    if found:
        add("PASS", "Analytics tag", "Seen in the page source. " + ", ".join(found))
    else:
        add("WARN", "Analytics tag", "None seen in the page source. It may load through a consent tool, so check by hand")

    # 5 safety
    if fparts.scheme == "https":
        mixed = sorted({r for r in page.resources if r.lower().startswith("http://")})
        if mixed:
            add("FAIL", "Mixed content", "%d files load over plain HTTP, first %s" % (len(mixed), mixed[0][:80]))
        else:
            add("PASS", "Mixed content", "No files load over plain HTTP")
    text_only = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", low)
    hits = [w for w in LEFTOVERS if w in text_only]
    if hits:
        add("WARN", "Leftovers", "Found in the page. " + ", ".join(hits))
    else:
        add("PASS", "Leftovers", "No placeholder text or local addresses seen")

    if "strict-transport-security" in headers:
        add("PASS", "HSTS header", "Strict-Transport-Security is set")
    else:
        add("WARN", "HSTS header", "Strict-Transport-Security is missing")
    if headers.get("x-content-type-options", "").lower() == "nosniff":
        add("PASS", "nosniff header", "X-Content-Type-Options is nosniff")
    else:
        add("WARN", "nosniff header", "X-Content-Type-Options nosniff is missing")
    csp = headers.get("content-security-policy", "")
    if "x-frame-options" in headers or "frame-ancestors" in csp:
        add("PASS", "Framing header", "The page says who may frame it")
    else:
        add("WARN", "Framing header", "No X-Frame-Options or frame-ancestors, so other sites can frame the page")
    if csp:
        add("PASS", "Content policy", "Content-Security-Policy is set")
    else:
        add("WARN", "Content policy", "Content-Security-Policy is missing")

    enc = headers.get("content-encoding", "")
    kb = len(body.encode("utf-8", errors="replace")) / 1024
    if enc:
        add("PASS", "Compression", "HTML is sent with %s, %.0f KB before compression" % (enc, kb))
    else:
        add("WARN", "Compression", "HTML is sent without compression, %.0f KB" % kb)

    print("Launch check for " + final)
    print("")
    for level, label, detail in rows:
        print("%-5s %-18s %s" % (level, label, detail))
    fails = sum(1 for r in rows if r[0] == "FAIL")
    warns = sum(1 for r in rows if r[0] == "WARN")
    passes = sum(1 for r in rows if r[0] == "PASS")
    print("")
    print("%d passed, %d warnings, %d failed" % (passes, warns, fails))
    if fails:
        print("Verdict  Not ready. Fix every FAIL line, then run this again.")
    elif warns:
        print("Verdict  No blockers found. Read each WARN line and decide.")
    else:
        print("Verdict  Clean on every automatic check.")
    print("This reads one page. Forms, payments, tracking events and redirects from old addresses still need a person.")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
