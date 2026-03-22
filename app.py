import os
import subprocess
password = "hardcoded_password_123"
subprocess.call(os.environ.get("CMD", "ls"), shell=True)
eval(input("Enter expression: "))
