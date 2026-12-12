"""sm_pin.py: pin the model revision and its output (item W2d of 0.1.3.7.6).

Each run of sm_traces.py, sm_cases.py, sm_probes.py and sm_harness.py calls start() at its beginning and finish()
at its end. finish() writes the complete output of the run to sm_logs/<run>.txt, and writes sm_manifest.txt (and
sm_manifest.json): the SHA-256 of each model file, of each input specification that the model transcribes, the
Python version, and, for each run, the command, the log file and the SHA-256 of the log. Then it prints the manifest.
"""
import datetime
import hashlib
import io
import json
import os
import platform
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SPECDIR = os.path.normpath(os.path.join(HERE, "..", "..", "..", "0.1.3.7 - First Implementation"))
INPUTS = [("0.1.3.7.2", "0.1.3.7.2 The Range State Machine.md"),
          ("0.1.3.7.4", "0.1.3.7.4 Security Decisions.md"),
          ("0.1.3.7.1", "0.1.3.7.1 Canonical Formats and Genesis.md"),
          ("0.1.3.7.5", "0.1.3.7.5 Read Query and Transaction Contract.md"),
          ("FMT tool", os.path.join("vectors", "compute_vectors.py"))]
MODEL = ["sm_model.py", "sm_traces.py", "sm_cases.py", "sm_probes.py", "sm_harness.py", "sm_pin.py", "dm_model8.py"]
LOGDIR = os.path.join(HERE, "sm_logs")
USES = {"sm_traces": ["sm_model.py", "sm_traces.py", "sm_cases.py", "sm_pin.py"],
        "sm_cases": ["sm_model.py", "sm_traces.py", "sm_cases.py", "sm_pin.py"],
        "sm_probes": ["sm_model.py", "sm_traces.py", "sm_cases.py", "sm_probes.py", "sm_pin.py"],
        "sm_harness": ["sm_model.py", "sm_harness.py", "dm_model8.py", "sm_pin.py"]}
JSON = os.path.join(HERE, "sm_manifest.json")
TXT = os.path.join(HERE, "sm_manifest.txt")


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


class Tee(io.TextIOBase):
    def __init__(self, out):
        self.out = out
        self.buf = io.StringIO()

    def write(self, s):
        self.out.write(s)
        self.buf.write(s)
        return len(s)

    def flush(self):
        self.out.flush()


_tee = None
_cmd = None


def start(argv=None):
    global _tee, _cmd
    argv = argv or sys.argv
    _cmd = "python " + " ".join([os.path.basename(argv[0])] + argv[1:])
    if _tee is None:
        _tee = Tee(sys.stdout)
        sys.stdout = _tee


def finish(run):
    global _tee
    if _tee is None:
        return
    text = _tee.buf.getvalue()
    sys.stdout = _tee.out
    _tee = None
    os.makedirs(LOGDIR, exist_ok=True)
    log = os.path.join(LOGDIR, run.replace(" ", "_").replace("=", "-") + ".txt")
    with open(log, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    try:
        with open(JSON, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError):
        data = {"runs": {}}
    data["model"] = {m: sha(os.path.join(HERE, m)) for m in MODEL if os.path.exists(os.path.join(HERE, m))}
    data["inputs"] = {k: sha(os.path.join(SPECDIR, p)) for k, p in INPUTS}
    data["python"] = platform.python_version()
    data["runs"][run] = {"command": _cmd,
                         "log": os.path.relpath(log, HERE).replace("\\", "/"), "sha256": sha(log),
                         "model_files": dict(data["model"]),
                         "time": datetime.datetime.now().isoformat(timespec="seconds")}
    with open(JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, sort_keys=True)
    lines = ["MANIFEST (W2d of 0.1.3.7.6): the model revision and its output", "",
             "Python " + data["python"], "", "Model files (SHA-256):"]
    lines += ["  %-16s %s" % (m, d) for m, d in sorted(data["model"].items())]
    lines += ["", "Input specifications (SHA-256):"]
    lines += ["  %-16s %s" % (k, data["inputs"][k]) for k, _ in INPUTS]
    lines += ["", "Runs (the latest of each; the log is the complete output):"]
    for r in sorted(data["runs"]):
        x = data["runs"][r]
        mf = x.get("model_files", {})
        uses = USES.get(r.split(" ")[0], list(data["model"]))
        diff = sorted(m for m in uses if mf.get(m) != data["model"].get(m))
        stale = "" if not diff else "   (STALE: a model file changed after the run: %s)" % ", ".join(diff)
        lines.append("  %-26s %s  %s  %s%s" % (r, x["sha256"], x["log"], x["command"], stale))
    with open(TXT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print("=" * 100)
    print("\n".join(lines))
