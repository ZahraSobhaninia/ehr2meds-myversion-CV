#!/usr/bin/env python3

import argparse
import subprocess
import yaml
import os


def main():
    # Parse CLI arguments
    parser = argparse.ArgumentParser(description="Run PREMEDS job locally.")
    parser.add_argument(
        "--config", type=str, required=True, help="Path to configuration YAML file."
    )
    args = parser.parse_args()

    # Load config YAML
    with open(args.config, "r") as f:
        config = yaml.safe_load(f)

    # Extract values
    input_dir = config.get("input_uri")
    output_dir = config.get("output_uri")
    pipeline_config_fp = config.get("pipeline_config_path")
    event_conversion_config_fp = config.get("event_conversion_config_path")

    # Validate required values
    if not all([input_dir, output_dir, pipeline_config_fp, event_conversion_config_fp]):
        raise ValueError("Missing required config values in YAML file.")

    # Path to the run.sh script
    run_sh_path = os.path.join("ehr2meds", "MEDS", "MEDS_transform", "run.sh")

    # Build the command
    cmd = [
        "bash",
        run_sh_path,
        input_dir,
        pipeline_config_fp,
        event_conversion_config_fp,
        output_dir
    ]

    # Print and run
    print(f"Running command: {' '.join(cmd)}\n")

    result = subprocess.run(cmd, capture_output=True, text=True)

    # Print output
    if result.returncode == 0:
        print("✅ Job completed successfully.\n")
        print(result.stdout)
    else:
        print("❌ Job failed.\n")
        print(result.stderr)


if __name__ == "__main__":
    main()
