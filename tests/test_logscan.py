import json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).parents[1]
def run(*args,stdin=None): return subprocess.run([sys.executable,str(ROOT/"logscan.py"),*args],input=stdin,capture_output=True,text=True)
def test_json_output_and_exit_code():
    r=run(str(ROOT/"sample.log"),"--json"); data=json.loads(r.stdout)
    assert r.returncode==1 and data["counts"]["ERROR"]==1 and data["total_lines"]==4
def test_threshold_allows_errors():
    assert run(str(ROOT/"sample.log"),"--max-errors","1").returncode==0
def test_stdin_pipe():
    r=run("-","--json",stdin="INFO ok\nINFO done\n"); assert r.returncode==0 and json.loads(r.stdout)["counts"]["INFO"]==2
def test_missing_file_is_usage_error():
    r=run("nope.log"); assert r.returncode==2 and "logscan:" in r.stderr and r.stdout==""
