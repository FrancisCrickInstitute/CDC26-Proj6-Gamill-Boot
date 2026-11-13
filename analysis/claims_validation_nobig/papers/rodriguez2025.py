"""Run the frozen rodriguez2025 claim validation; see VALIDATION_CONTRACT.md."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from validate import main
if __name__ == "__main__":
    main("rodriguez2025")
