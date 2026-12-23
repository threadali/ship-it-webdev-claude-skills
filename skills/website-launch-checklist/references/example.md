# Worked example. The live check script and how to read it

The script was run on 23 December 2026 against example.com, a public test address. The output is unedited.

```
python scripts/launch_check.py https://example.com
```
```
Launch check for https://example.com

PASS  Page loads         Status 200 at https://example.com
PASS  HTTPS              The page is served over HTTPS
PASS  Redirect chain     No redirects before the page
FAIL  HTTP to HTTPS      Plain HTTP does not redirect to HTTPS
FAIL  One address        Both example.com and www.example.com serve the site. Redirect one to the other
PASS  Title              14 characters "Example Domain"
WARN  Meta description   Missing. Search engines will pick their own text
WARN  Canonical          No canonical link on the page
PASS  Open to search     No noindex in the page or its headers
WARN  robots.txt         Not found at https://example.com/robots.txt
WARN  XML sitemap        No XML sitemap found at https://example.com/sitemap.xml
PASS  Missing pages      A made up address returns 404
PASS  Mobile viewport    Viewport tag is set
PASS  Language           The html tag says lang="en"
WARN  Main heading       0 h1 headings on the page, aim for one
PASS  Image alt text     No images on the page
PASS  Favicon            Found
WARN  Share preview      og:title or og:image is missing, so shared links look bare
WARN  Analytics tag      None seen in the page source. It may load through a consent tool, so check by hand
PASS  Mixed content      No files load over plain HTTP
PASS  Leftovers          No placeholder text or local addresses seen
WARN  HSTS header        Strict-Transport-Security is missing
WARN  nosniff header     X-Content-Type-Options nosniff is missing
WARN  Framing header     No X-Frame-Options or frame-ancestors, so other sites can frame the page
WARN  Content policy     Content-Security-Policy is missing
PASS  Compression        HTML is sent with gzip, 1 KB before compression

13 passed, 11 warnings, 2 failed
Verdict  Not ready. Fix every FAIL line, then run this again.
This reads one page. Forms, payments, tracking events and redirects from old addresses still need a person.
```

## How the skill turns that into a report
| Priority | Finding | Why it matters | Fix |
|---|---|---|---|
| Before launch | Plain HTTP does not redirect | Old links and typed addresses land on an insecure copy | One permanent redirect from HTTP to HTTPS at the server or the CDN |
| Before launch | Both the bare and the www address serve the site | Search engines see two sites and split the signals | Pick one, redirect the other with a 301, set the canonical to match |
| Launch week | No meta description, canonical, sitemap or robots.txt | Slower and messier indexing | Add them, then submit the sitemap in the search console |
| Launch week | No analytics tag seen | The first weeks of traffic would go unmeasured | Confirm by hand in the tag tool, since a consent banner can hide it from the script |
| Soon after | Four security headers missing | Not a launch blocker for a brochure site, expected on anything with a login | Add them at the server or the CDN |

## What the script cannot see
It read one page. The redirect map from the old site, the contact form reaching a real inbox, the conversion events and the payment flow each need a person to try them, and the report lists them as not checked until someone has.
