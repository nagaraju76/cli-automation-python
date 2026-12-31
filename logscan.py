#!/usr/bin/env python3
"""Scan logs, count levels, fail CI when errors exceed a threshold."""
import argparse, json, re, sys
from collections import Counter
LEVEL=re.compile(r"\b(DEBUG|INFO|WARN|ERROR|FATAL)\b")
def scan(lines):
    counts=Counter(); errors=[]
    for n,line in enumerate(lines,1):
        m=LEVEL.search(line)
        if m:
            counts[m.group(1)]+=1
            if m.group(1) in ("ERROR","FATAL"): errors.append({"line":n,"text":line.strip()})
    return counts,errors
def main(argv=None):
    p=argparse.ArgumentParser(prog="logscan"); p.add_argument("file",help="log file, or - for stdin")
    p.add_argument("--json",action="store_true"); p.add_argument("--level",choices=["DEBUG","INFO","WARN","ERROR","FATAL"])
    p.add_argument("--max-errors",type=int,default=0)
    a=p.parse_args(argv)
    try: lines=sys.stdin.readlines() if a.file=="-" else open(a.file).readlines()
    except OSError as e: print(f"logscan: {e}",file=sys.stderr); return 2
    counts,errors=scan(lines)
    if a.level: errors=[e for e in errors if a.level in e["text"]]
    result={"counts":dict(counts),"errors":errors,"total_lines":len(lines)}
    print(json.dumps(result,indent=2) if a.json else "\n".join([*(f"{k}: {v}" for k,v in sorted(counts.items())),*(f"line {e['line']}: {e['text']}" for e in errors)]))
    return 1 if counts["ERROR"]+counts["FATAL"]>a.max_errors else 0
if __name__=="__main__": raise SystemExit(main())
