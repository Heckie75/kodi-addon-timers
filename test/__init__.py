from pathlib import Path
import sys


WORKSPACE = Path(__file__).resolve().parent.parent

for path in (
    WORKSPACE / "test" / "support",
    WORKSPACE / "script.timers",
):
    path_text = str(path)
    if path_text not in sys.path:
        sys.path.insert(0, path_text)
