"""Local simulation of the job order and deploy gate in ci-cd.yml."""
import os
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import yaml


class Hook(BaseHTTPRequestHandler):
    def do_POST(self):
        self.send_response(200); self.end_headers()
        self.wfile.write(b"mock hook: deployment request accepted\n")
    def log_message(self, *a): pass

srv = HTTPServer(("127.0.0.1", 8799), Hook)
threading.Thread(target=srv.serve_forever, daemon=True).start()
with open(".github/workflows/ci-cd.yml", encoding="utf-8") as file:
    wf = yaml.safe_load(file)
deploy_cmd = wf["jobs"]["deploy"]["steps"][0]["run"]

event, ref = sys.argv[1], sys.argv[2]
print(f"event={event}  ref={ref}")
r = subprocess.run(
    [sys.executable, "run_tests.py"],
    check=False,
    capture_output=True,
    text=True
)
print(r.stdout.strip())
print("job test   :", "success" if r.returncode == 0 else "failure")
if r.returncode != 0:
    print("job deploy : skipped (needs: test)")
elif not (event == "push" and ref == "refs/heads/main"):
    print("job deploy : skipped (if condition is false)")
else:
    out = subprocess.run(
    deploy_cmd,
    shell=True,
    check=False,
    capture_output=True,
    text=True,
    env={
        **os.environ,
        "DEPLOY_HOOK": "http://127.0.0.1:8799/deploy",
        "no_proxy": "127.0.0.1"
    }
)
    print(out.stdout.strip())
    print("job deploy :", "success" if out.returncode == 0 else "failure")
srv.shutdown()
