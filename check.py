from pathlib import Path
import json
import subprocess
import sys
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
spec = json.loads((root / "check.json").read_text(encoding="utf-8"))
command = [sys.executable if item == "{python}" else item for item in spec["command"]]
result = subprocess.run([*command, "sample.json"], cwd=root, check=True, capture_output=True, text=True)
report = json.loads(result.stdout)
assert all(report[key] == value for key, value in spec["expected"].items()), report
invalid = subprocess.run([*command, "check.json"], cwd=root, capture_output=True, text=True)
assert invalid.returncode == 2 and invalid.stderr, "Malformed input was accepted"
def verify(payload, valid=True):
    with TemporaryDirectory() as tmp:
        fixture = Path(tmp) / "regression.json"
        fixture.write_text(json.dumps(payload), encoding="utf-8")
        result = subprocess.run([*command, str(fixture)], cwd=root, capture_output=True, text=True)
    assert result.returncode == (0 if valid else 2), result.stderr
    if valid:
        return json.loads(result.stdout)


anchors = [[-878501245978372, -418863824517708], [-431989019954382, 673049619741218]]
aligned = verify({"anchors": anchors, "samplesMs": [anchors[0][0], anchors[1][0], 0]})
assert aligned["mappedMs"][:2] == [anchor[1] for anchor in anchors], aligned
assert aligned["extrapolatedIndices"] == [2] and aligned["extrapolated"] == 1, aligned
print("Sample, invalid input and regression checks passed.")
