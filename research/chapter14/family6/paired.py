"""Compare two isolated policies including a cold restart at an uneven cut."""
from pathlib import Path
import json
import subprocess
import sys
from tempfile import TemporaryDirectory
from build import tagged
from measure import run

here = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Enable assertions")
gp = sys.argv[1]
base = (here.parent/"family5/segmented.gp").read_text()
policies = {"dense":base, "tagged":tagged(base,(here/"tagged.gp").read_text())}

def segment(policy, state, stop):
    hi, R, S = state
    source = policy.split("stream(8533889103720620666,")[0]
    source += (here/"adjacent.gp").read_text()
    source += f"advance({hi},{stop},{R},{S});\nquit\n"
    out = subprocess.check_output([gp,"-fq","-s","256M"],input=source,text=True)
    result, measurements = map(json.loads,out.splitlines())
    assert result[0] == stop-1
    return result, measurements

def adjacent():
    top = 27*14606410497+50003
    stop = top-5*32768+1
    initial = [top,[0]*27,[0]*81]
    expected = None
    for label,policy in policies.items():
        value, costs = segment(policy,initial,stop)
        print(label,"adjacent trace calls, generation ms, accumulation ms",costs,flush=True)
        assert all(any(row) for row in value[1:])
        if expected is None:
            expected = value,costs[0]
        assert expected == (value,costs[0])
        # Checkpoint after both rows have started. Start a fresh process
        # without either cache and transfer only the serialized row state.
        cut = top-73129
        saved,_ = segment(policy,initial,cut+1)
        resumed,_ = segment(policy,saved,stop)
        assert value == resumed
    print("Cold restarts and both policy outputs agree.",flush=True)

if __name__=="__main__":
    if sys.argv[2:]==["--adjacent"]:
        adjacent()
    elif sys.argv[2:]:
        raise SystemExit("expected GP path and optionally --adjacent")
    else:
        with TemporaryDirectory() as tmp:
            for label,policy in policies.items():
                path = Path(tmp)/f"{label}.gp"
                path.write_text(policy)
                log = path.with_suffix(".log")
                run(gp,path,log)
                subprocess.run([sys.executable,"-B",here.parent/"family5/verify.py",log],check=True)
        adjacent()
