"""Run in the isolated SER5 work directory with disposable card images only."""
from pathlib import Path
import argparse
import re
import socket
import subprocess
import sys
import time

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run",action="store_true",help="execute tests on the isolated SER5 bench")
    args=parser.parse_args()
    lines=Path("scenarios.txt").read_text(encoding="utf-8").splitlines()
    if not lines or len(set(lines))!=len(lines):
        raise SystemExit("Empty or duplicate scenario")
    logs=set()
    for line in lines:
        if not re.fullmatch(r"[a-zA-Z0-9_]+(?: [a-zA-Z0-9_-]+)+",line):
            raise SystemExit("Invalid scenario "+line)
        script=Path(line.split()[0]+".py")
        if not script.is_file():raise SystemExit("Missing "+str(script))
        log=line.replace(" ","-")+".log"
        if log in logs:raise SystemExit("Log name collision "+log)
        logs.add(log)
    print(len(lines),"scenarios")
    if not args.run:return 0
    if socket.gethostname()!="ser5-infra":raise SystemExit("Isolated SER5 bench required")
    failed=0
    with Path("bilan.txt").open("x") as results:
        for index,line in enumerate(lines,1):
            script,*params=line.split()
            start=time.monotonic()
            with Path(line.replace(" ","-")+".log").open("x") as out:
                code=subprocess.run([sys.executable,"-Bu",script+".py",*params],
                                    stdout=out,stderr=subprocess.STDOUT).returncode
            print(line,code,file=results,flush=True)
            print(index,line,code,round(time.monotonic()-start,2),flush=True)
            failed+=code!=0
    print("Failures",failed)
    return int(bool(failed))

if __name__=="__main__":raise SystemExit(main())
