import sys
import subprocess
from pathlib import Path
import yaml

def load_config(config_file: Path) -> dict:
    try:
        with open(config_file, 'r') as file:
            return yaml.safe_load(file)
    except FileNotFoundError as e:
        print(f"Error: {e.strerror}")
        sys.exit(1)

def adb_pm(package_id: str, package_action: str):
    match package_action:
        case "uninstall":
            cmd = ["adb", "shell", "pm", "uninstall", "--user", "0", package_id]
        case "reinstall":
            cmd = ["adb", "shell", "cmd", "package", "install-existing", package_id]
        case "skip":
            cmd = None
            print(f"Skipping {package_id}")
        case _:
            raise ValueError(f"Unsupported package_action: {package_action}")

    try:
        if cmd:
            result = subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"ADB command failed for {package_id} ({package_action}): {e.stderr.strip() or e.stdout.strip()}")
        return None

def apm_loop(config: dict):
    for package in config["apm_packages"]:
        adb_pm(package["id"], package["action"])

def main():
    if(len(sys.argv) < 2):
        print("No config file provided! Try again")
        sys.exit
    else:
        config = load_config(Path(sys.argv[1]))
        apm_loop(config)

if __name__ == "__main__":
    main()