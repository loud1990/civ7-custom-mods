import sys
from pathlib import Path

# Make the generator and validator importable as top-level modules.
SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
