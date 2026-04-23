# Environment Setup and Fixes

This document tracks the changes made to the `lending-bench` environment to get it operational.

## Changes Index

### 1. Redis Configuration Fixes
- **Files**: `config/redis_cache.conf`, `config/redis_queue.conf`
- **Issue**: The `dir` directive path was split across two lines (line 2 and 3), causing Redis to fail with a "Bad directive or wrong number of arguments" error.
- **Fix**: 
    - Joined the path onto a single line.
    - Updated/corrected the absolute destination path to: `dir /Users/saketprasad/Downloads/lending-bench/config/pids`.
    - Ensured all absolute paths (including `pidfile` and `aclfile`) correctly point to the current project location.

### 2. Python Environment Reconstruction
- **Issue**: The existing `env` folder contained symlinks to Python 3.13, which was nicht present or inaccessible on the system. This caused `bench` commands to fail with `FileNotFoundError`.
- **Fix**: 
    - Removed the broken `env` directory.
    - Recreated the virtual environment using Python 3.11.7: `python3.11 -m venv env`.
    - Verified the new environment points to a valid Python 3.11 installation.

### 3. Application Re-installation (Python)
- **Fix**: Re-installed the core apps in editable mode to link them to the new virtual environment:
    - `pip install -e apps/frappe`
    - `pip install -e apps/erpnext`
    - `pip install -e apps/lending`

### 4. Node.js Dependency Management
- **Fix**: Installed `node_modules` for the `frappe` app.
- **Note**: Used a custom cache directory (`/tmp/npm-cache`) to bypass `EPERM` (Permission Denied) errors when accessing the default `~/.npm` cache.

### 5. Build System Troubleshooting
- **Status**: Identified that `bench build` (and underlying `esbuild`/`yarn` commands) are encountering `EPERM` issues during process spawning and cache creation within the restricted environment. 
- **Current Workaround**: Manual execution of build steps with redirected cache folders where possible.

### 6. Branding/Logo Fix
- **File**: `apps/frappe/frappe/core/doctype/navbar_settings/navbar_settings.py`
- **Issue**: The `get_app_logo` function had a logic bug where it only supported exactly one app override (checked if `len(logos) == 2`). Since there are 3 apps providing logo hooks (frappe, lending, erpnext), it defaulted back to the Frappe logo.
- **Fix**: Updated the logic to always pick the last logo in the hooks list (`logos[-1]`), allowing any number of apps to override the logo.
- **Command**: Ran `bench --site site1.local clear-cache` to apply the change.

