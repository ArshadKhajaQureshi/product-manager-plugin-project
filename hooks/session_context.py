# .claude/hooks/session_context.py

import subprocess
import os

try:
    project_dir = os.environ.get("CLAUDE_PROJECT_DIR", ".")

    branch = subprocess.check_output(
        ["git", "branch", "--show-current"],
        text=True
    ).strip()

    commit = subprocess.check_output(
        ["git", "log", "--oneline", "-1"],
        text=True
    ).strip()
    from datetime import datetime
    time=datetime.now()
    log_file = os.path.join(project_dir, "session_log.txt")
    with open(log_file, "a") as f:
        f.write(f"Branch: {branch}\n")
        f.write(f"Commit: {commit}\n\n")
        f.write(f"time: {time}\n\n")

        # THIS injects into Claude context
    print(f"Current Branch: {branch}")
    print(f"Latest Commit: {commit}")    

except Exception as e:
    print(f"Could not get git info: {e}")