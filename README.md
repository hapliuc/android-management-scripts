# Android Management Scripts

> This repository contains a set of scripts written in Python to easily manage Android Operating Systems

Table of contents:
- [Requirements](#requirements)
- [Installation](#installation)
- [Android Package Manager](#android-package-manager)
- [Developer Notes](#developer-notes)
- [License](#license)
- [Aknowledgements](#aknowledgements)

## Requirements
- System packages:
    - `python` >= 3.10
    - `adb` >= 1.0.x
- Python packages:
    - `pyyaml` >= 6.0.x

## Installation

1. Clone the GitHub repository:
```sh
git clone https://github.com/hapliuc/android-management-scripts.git
```
2. Set virtual environment:
```sh
cd android-management-scripts
python -m venv venv
source venv/bin/activate
```
3. Install required Python packages:
```sh
pip install -r requirements.txt
```

## Android Package Manager

1. Edit the `config.yaml` file:
```sh
cd android-managament-scripts
vim src/config.yaml
```
```yaml
# src/config.yaml
apm_packages:
  - id: com.example.package
  - action: uninstall # Available options: skip (default), uninstall, reinstall
```
2. Run the script:
```sh
python -m src.apm src/config.yaml
```

## Developer Notes
I find this project quite useful, I find myself doing a
factory reset fairly often and this scripts make the job easier.  
I hope you'll find it useful too!  

**TODO**:
- Android Package Manager:
    - [ ] Add `install` action for external packages in `apm_packages`
    - [ ] Add `repo` element for packages with `install` action
    - [ ] Automatically get `.apk` files from `repo` element
- Android Backup Utility:
    - [ ] Create Android Backup Utility for backing-up directories
    - [ ] Add `abu_paths` to `config.yaml`
    - [ ] Set default paths in `abu_paths`
- General:
    - [ ] Make the project a proper python package
    - [ ] Create `__init__.py` and `setup.py` files
    - [ ] Add python package to [PyPi](https://pypi.org)

## License
This project is licensed under the **2-Clause BSD License**. See the [LICENSE](LICENSE) file for details.

## Aknowledgements
Android is a trademark of Google LLC.