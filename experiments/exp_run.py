import os
import sys
import subprocess

V = [0, 5] ##version of ant sim

S = [15, 25, 35] ##sample sizes specific for w 6 workers (5 active)

R = [0.001, 0.01] ##step size learning Rate

L = [10, 40] ##Hidden layers

metaIniPath = "es_ant_meta.ini"
expFilePathTmp = "runs/es_ant_@V_@S_@R_@L"

metaFile = open(metaIniPath, "r").read()

for v in V:
    for s in S:
        for r in R:
            for l in L:
                expFilePath = expFilePathTmp.replace("@V", str(v))
                expFilePath = expFilePath.replace("@S", str(s))
                expFilePath = expFilePath.replace("@R", str(r))
                expFilePath = expFilePath.replace("@L", str(l))
                if os.path.exists(expFilePath):
                    print("[ skip ] already exists")
                    break
                os.mkdir(expFilePath)

                expFileTxt = metaFile.replace("@V", str(v))
                expFileTxt = expFileTxt.replace("@S", str(s))
                expFileTxt = expFileTxt.replace("@R", str(r))
                expFileTxt = expFileTxt.replace("@L", str(l))
                #print(expFileTxt)
                expFile = open(expFilePath+".ini", "w").write(expFileTxt)

                ##python bin/es.py -f es_ant3.ini -o _ant -w 5

                ##cd runs
                ##python ../../bin/es.py -f {expFilePath}.ini -o {expFilePath} -w 6
                ##output console out into log.txt
                _here = os.path.dirname(os.path.abspath(__file__))   # .../experiments
                _repo = os.path.dirname(_here)                       # repo root
                _es_py = os.path.join(_repo, "bin", "es.py")
                _runs  = os.path.join(_here, "runs")

                _ini = os.path.basename(expFilePath) + ".ini"        # -f
                _out = os.path.basename(expFilePath)                 # -o
                _log = os.path.join(expFilePath, "log.txt")          # console -> log

                print(f"[ run ] {_out}  -> {_log}")
                with open(_log, "w") as _logf:
                    _proc = subprocess.run(
                        [sys.executable, _es_py, "-f", _ini, "-o", _out, "-w", "6"],
                        cwd=_runs, stdout=_logf, stderr=subprocess.STDOUT,
                    )
                # NB: success == returncode 255 (es.py parent exits sys.exit(-1)); failure == 1.
                #     Never use check=True here. Verify by the output file instead:
                _ok = os.path.exists(os.path.join(expFilePath, "S1.fit"))
                print(f"[done] {_out}  rc={_proc.returncode}  ok={_ok}")