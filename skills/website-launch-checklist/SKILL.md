---
name: website-launch-checklist
description: Check a new website, a redesign or a site migration before and after it goes live so it launches without losing traffic or leads, covering HTTPS and redirects from every old address, indexing and noindex leftovers, robots.txt and the XML sitemap, titles and canonicals, analytics and conversion tracking, forms and email delivery, 404 pages, mobile, speed, security headers, backups and legal pages. Includes a small script that checks a live address and prints pass, warn or fail. Use when asked for a website launch checklist, a go live or pre launch check, a redesign or domain migration plan, a redirect map, a staging to production check, or why traffic dropped after a launch.
metadata:
  version: 1.0.0
---

# Website launch checklist

Launch day is when small leftovers do the most damage. A noindex tag carried over from staging, a form that emails nobody, old addresses that lead nowhere. This skill checks the things that quietly cost traffic and leads, before the launch and again after.

**Source.** Built from the launch checks the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) runs on client sites. We are an SEO agency, so the search side of a launch gets the same care as the code.

## Before you start (restate in four lines)
1. What is launching. A new site, a redesign on the same domain, a move to a new domain or platform.
2. The old site, if any. Its address, its traffic and its best pages.
3. The staging address and the live address.
4. The launch date and who can change DNS, the server and the tracking.

## The method
1. **Take a snapshot of the old site** before anything changes. Every address (from the sitemap, a crawl and the analytics top pages), its title, and the top pages by search visits and by leads. This is the baseline everything is checked against.
2. **Build the redirect map.** Every old address goes to its closest new page with a permanent redirect. Use the table below.
3. **Run the checklist on staging** and fix what fails.
4. **Launch**, with the steps and the way back written down.
5. **Run the script on the live address** within minutes.
6. **Check by hand what a script cannot.** Forms, payments, tracking events, the redirects.
7. **Watch for four weeks.** Search visits, indexed pages, 404 reports and leads against the baseline.

## The live check script
```
python scripts/launch_check.py https://example.com
```
It reads one page and the files around it and prints PASS, WARN or FAIL for HTTPS, the HTTP to HTTPS redirect, one address for www and bare domain, title, meta description, canonical, noindex, robots.txt, the XML sitemap, the 404 page, viewport, headings, alt text, favicon, share preview, analytics tag, mixed content, placeholder leftovers, security headers and compression. Standard library only. It sends plain GET requests and changes nothing. Run it on the home page and on one page of each type.

## Redirect map
| Old page | Send it to |
|---|---|
| Has a direct match | The matching new page |
| Merged into another page | The page that now covers the topic |
| Dropped with no replacement | The closest parent category. If nothing is close, let it return 410 or 404 |
| Old address with query strings or uppercase | The clean new address |
| HTTP or the other host version | The single HTTPS address, in one hop |

Never send everything to the home page. Search engines treat that as missing pages and visitors are lost. Test every line of the map after launch and keep the redirects for at least a year.

## The checklist
| Area | Check |
|---|---|
| Search | No noindex left from staging. robots.txt does not block the site. Sitemap lists only live, indexable addresses and is submitted |
| Addresses | HTTPS everywhere. One version of the host. Every redirect is permanent and takes one hop. Internal links point at final addresses |
| Pages | Unique title and one main heading on each. Canonical points at the live domain, not staging. Structured data still present and valid |
| Tracking | Analytics tag fires once per page. Conversions record on a real test. Consent banner works. Search Console verified for the new address |
| Forms and email | Every form sent once for real. The lead arrives where it should. Sender domain is set up so mail does not land in spam |
| Content | No placeholder text, no test products, no staging links, no broken images |
| Experience | Works at phone width. Keyboard can reach everything. Missing pages return 404 with a helpful page |
| Speed | Images sized and compressed. Caching and compression on. Largest pages checked on a phone connection |
| Safety | Backups scheduled and a restore tried. Admin accounts reviewed. Security headers set. Staging closed to the public and to crawlers |
| Legal | Privacy policy, cookie notice, terms and contact details present and current |
| Launch day | DNS records listed with the old values. Lifetimes lowered a day before. Rollback written. Certificate valid on every host name |

## After launch
- Day 1. Script on key pages, every redirect tested, a form sent, a test order, tracking seen in real time.
- Week 1. Search Console checked for coverage errors and 404 reports. Fix and add redirects for anything missed.
- Weeks 2 to 4. Search visits and leads against the baseline. A small dip for a few weeks is normal on a domain move. A drop on unchanged pages is not and needs a look.

## Rules that matter
- No launch without a redirect map when old addresses exist.
- Do not change the design, the addresses and the content all at once if it can be avoided. When traffic moves you will not know why.
- Never promise that rankings will hold. Say what protects them and what is outside anyone's control.
- Nothing is switched, purged or submitted without a person's yes.
- The old site stays restorable until the new one has been stable for a month.

## Output format
1. Verdict. Ready, ready after fixes, or not ready.
2. The checklist table with pass, fail or not checked and the fix for each fail.
3. The redirect map, or the list of old addresses still unmapped.
4. The script output for each address checked.
5. What a person must still test by hand.
6. The watch plan for the next four weeks and the baseline numbers.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`deploy-and-rollback` for the switch itself. `browser-e2e-test` for the forms and flows. `project-handover` for what the client receives. Deeper search work belongs to the Page One set and page speed to the Fast Lane set.

## Limits
Say which addresses you checked, whether the old site baseline was real data or missing, and that search results after launch depend on search engines and cannot be guaranteed.
