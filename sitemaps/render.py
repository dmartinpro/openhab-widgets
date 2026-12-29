#!/usr/bin/env python3
"""Render an anonymized page template into openHAB JSON.

Usage: render.py <name> [--deploy]
Reads   sitemaps/<name>.page.yaml         (committed, <PLACEHOLDER> strings)
        sitemaps/<name>.values.yaml       (git-ignored, PLACEHOLDER: real value)
Prints the page JSON; with --deploy, PUTs it to $OH_URL (needs $OH_TOKEN).
"""
import json, os, re, sys, urllib.request
import yaml

d = os.path.dirname(os.path.abspath(__file__))
name = sys.argv[1]
page = yaml.safe_load(open(f"{d}/{name}.page.yaml"))
values = yaml.safe_load(open(f"{d}/{name}.values.yaml"))

def sub(x):
    if isinstance(x, str):
        def rep(m):
            if m.group(1) not in values:
                sys.exit(f"missing value for <{m.group(1)}>")
            return str(values[m.group(1)])
        return re.sub(r"<([A-Z0-9_]+)>", rep, x)
    if isinstance(x, list):
        return [sub(i) for i in x]
    if isinstance(x, dict):
        return {k: sub(v) for k, v in x.items()}
    return x

out = sub(page)
if "--deploy" in sys.argv:
    req = urllib.request.Request(
        f"{os.environ['OH_URL']}/rest/ui/components/ui:page/{out['uid']}", method="PUT",
        data=json.dumps(out).encode(),
        headers={"Authorization": "Bearer " + os.environ["OH_TOKEN"], "Content-Type": "application/json"})
    print(urllib.request.urlopen(req, timeout=15).status)
else:
    print(json.dumps(out, ensure_ascii=False, indent=1))
