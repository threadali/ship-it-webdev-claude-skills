# Worked example. Reading an access log after a bad afternoon

The script was run on a sample access log of 600 requests in the combined format with the response time as the last field. The log was generated for this example, with made up addresses from a documentation range. The output is unedited apart from the file path.

```
python scripts/log_summary.py access.log --top 4
```
```
Access log summary  access.log
Requests            600  (0 lines not understood)
Period              12/Mar/2026:14:00:00 +0000  to  12/Mar/2026:14:49:55 +0000
Visitors            79 distinct addresses
Status classes      2xx 445  4xx 143  5xx 12
5xx error rate      2.00%
404 share           23.83%
Busiest minute      12/Mar/2026:14:00  12 requests
Response time       p50 0.116s  p95 0.690s  max 5.567s
Paths with most 5xx
      12  /api/checkout
Paths with most 404
      73  /wp-login.php
      70  /old-services.html
Slowest paths by p95 (3 requests or more)
    3.486s     77  /api/checkout
    0.279s     73  /api/cart
    0.220s     70  /blog/launch-notes
    0.188s     75  /contact
```

## What the skill reports from it
| Finding | Evidence | Meaning | Move |
|---|---|---|---|
| Checkout is failing | Every one of the twelve 5xx is on `/api/checkout`, and its p95 is 3.5 seconds against 0.3 or less elsewhere | One bug or one slow dependency behind checkout, not a sick server | Read the application errors for that route. The payment provider is the first suspect, since slow and failing together points at a call that times out |
| An old page was never redirected | 70 requests for `/old-services.html` returned 404 | People and search engines still follow the old address | Add a 301 to the new services page |
| Bots are probing | 73 requests for `/wp-login.php` on a site that is not WordPress | Background noise | No fix needed. Leave it out of the error alerts so it does not hide real 404s |
| The 404 share is high | 23.83 percent | Almost all of it is the two paths above | It will drop once the redirect is in |

## The alerts this log argues for
1. 5xx on `/api/checkout` above 2 percent for five minutes, sent to a phone.
2. Checkout p95 above two seconds for ten minutes, sent to the team channel.
3. A weekly look at the top 404 paths, no alert.

## What the log cannot say
Why checkout failed. An access log shows that a request failed and how long it took. The reason is in the application log and the error tracker, found by the request ID.
