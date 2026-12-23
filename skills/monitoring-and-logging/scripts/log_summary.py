"""Summarise a web server access log (common or combined format). Standard library only.

Usage:
  python log_summary.py access.log
  python log_summary.py access.log --top 5 --json

Works with the default nginx, Apache and Caddy access log lines. If the last field on a
line is a number with a decimal point (for example nginx $request_time), it is read as
the response time in seconds. IP addresses are counted but never printed, and query
strings are removed from paths.
"""
import json
import re
import sys
from collections import Counter, defaultdict

LINE = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ \[(?P<time>[^\]]+)\] "(?P<method>[A-Z]+) (?P<path>\S+)[^"]*" (?P<status>\d{3}) (?P<size>\S+)(?P<rest>.*)$'
)
TAIL_TIME = re.compile(r"(\d+\.\d+)\s*$")


def percentile(values, p):
    values = sorted(values)
    if not values:
        return None
    k = max(0, min(len(values) - 1, int(round(p / 100.0 * len(values) + 0.5)) - 1))
    return values[k]


def summarise(path, top):
    total = bad = 0
    classes = Counter()
    statuses = Counter()
    err_paths, missing_paths = Counter(), Counter()
    minutes = Counter()
    ips = set()
    times = defaultdict(list)
    all_times = []
    first = last = None
    with open(path, encoding="utf-8", errors="replace") as fh:
        for raw in fh:
            m = LINE.match(raw.strip())
            if not m:
                if raw.strip():
                    bad += 1
                continue
            total += 1
            status = int(m.group("status"))
            route = m.group("path").split("?", 1)[0]
            classes["%dxx" % (status // 100)] += 1
            statuses[status] += 1
            ips.add(m.group("ip"))
            stamp = m.group("time")
            first = first or stamp
            last = stamp
            minutes[stamp[:17]] += 1
            if status >= 500:
                err_paths[route] += 1
            elif status == 404:
                missing_paths[route] += 1
            t = TAIL_TIME.search(m.group("rest"))
            if t:
                sec = float(t.group(1))
                times[route].append(sec)
                all_times.append(sec)
    slow = sorted(
        ((percentile(v, 95), len(v), k) for k, v in times.items() if len(v) >= 3),
        reverse=True,
    )[:top]
    busiest = minutes.most_common(1)
    return {
        "file": path.replace("\\", "/"),
        "requests": total,
        "lines_not_understood": bad,
        "from": first,
        "to": last,
        "visitors": len(ips),
        "status_classes": dict(sorted(classes.items())),
        "error_rate_5xx_percent": round(100.0 * classes.get("5xx", 0) / total, 2) if total else 0.0,
        "not_found_percent": round(100.0 * statuses.get(404, 0) / total, 2) if total else 0.0,
        "top_5xx_paths": err_paths.most_common(top),
        "top_404_paths": missing_paths.most_common(top),
        "busiest_minute": {"minute": busiest[0][0], "requests": busiest[0][1]} if busiest else None,
        "response_time_seconds": {
            "p50": percentile(all_times, 50),
            "p95": percentile(all_times, 95),
            "max": max(all_times),
        } if all_times else None,
        "slowest_paths_p95": [{"path": k, "p95": p, "requests": n} for p, n, k in slow],
    }


def show(s):
    print("Access log summary  %s" % s["file"])
    print("Requests            %d  (%d lines not understood)" % (s["requests"], s["lines_not_understood"]))
    if not s["requests"]:
        print("No request lines were recognised. Is this the common or combined log format?")
        return
    print("Period              %s  to  %s" % (s["from"], s["to"]))
    print("Visitors            %d distinct addresses" % s["visitors"])
    print("Status classes      " + "  ".join("%s %d" % kv for kv in s["status_classes"].items()))
    print("5xx error rate      %.2f%%" % s["error_rate_5xx_percent"])
    print("404 share           %.2f%%" % s["not_found_percent"])
    b = s["busiest_minute"]
    print("Busiest minute      %s  %d requests" % (b["minute"], b["requests"]))
    rt = s["response_time_seconds"]
    if rt:
        print("Response time       p50 %.3fs  p95 %.3fs  max %.3fs" % (rt["p50"], rt["p95"], rt["max"]))
    else:
        print("Response time       not in this log")
    for title, rows in (("Paths with most 5xx", s["top_5xx_paths"]), ("Paths with most 404", s["top_404_paths"])):
        print(title)
        if not rows:
            print("  none")
        for route, n in rows:
            print("  %6d  %s" % (n, route))
    if s["slowest_paths_p95"]:
        print("Slowest paths by p95 (3 requests or more)")
        for row in s["slowest_paths_p95"]:
            print("  %7.3fs  %5d  %s" % (row["p95"], row["requests"], row["path"]))


def main(argv):
    top = 10
    if "--top" in argv:
        i = argv.index("--top")
        top = int(argv[i + 1])
        del argv[i:i + 2]
    as_json = "--json" in argv
    files = [a for a in argv if not a.startswith("--")]
    if len(files) != 1:
        print(__doc__.strip())
        return 2
    try:
        s = summarise(files[0], top)
    except OSError as e:
        print("Cannot read %s (%s)" % (files[0], e))
        return 2
    if as_json:
        print(json.dumps(s, indent=2))
    else:
        show(s)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
