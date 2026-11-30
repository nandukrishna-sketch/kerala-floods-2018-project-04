
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PYTHON = sys.executable


def run_stage(stage_name, script_path):

    print("\n" + "=" * 50)
    print(stage_name)
    print("=" * 50)

    script = BASE_DIR / script_path

    if not script.exists():
        print("ERROR: Script not found:", script)
        return False

    result = subprocess.run(
        [PYTHON, str(script)],
        cwd=BASE_DIR
    )

    if result.returncode != 0:
        print("ERROR: Stage failed:", stage_name)
        return False

    print(stage_name, "completed successfully!")
    return True


def main():

    print("\nKERALA FLOODS 2018")
    print("COMPLETE PROJECT PIPELINE")

    stages = [
        (
            "STAGE 1: DATA INGESTION AND CLEANING",
            "src/ingestion/clean_data.py"
        ),
        (
            "STAGE 2: DATA ANALYSIS",
            "src/analysis/analyze_data.py"
        ),
        (
            "STAGE 3: DATA VISUALIZATION",
            "src/visualization/visualization_1.py"
        )
    ]

    for stage_name, script_path in stages:

        success = run_stage(stage_name, script_path)

        if not success:
            print("\nPIPELINE STOPPED.")
            return

    print("\n" + "=" * 50)
    print("ALL PROJECT STAGES COMPLETED SUCCESSFULLY!")
    print("=" * 50)


if __name__ == "__main__":
    main()
