"""
Sample bad Python code — intentional issues for testing scanners.
"""
import os
import subprocess

# No docstrings, bad practices, security issues

def process(data, flag, x, y, z, mode, extra):
    if flag == True:  # noqa: E712
        if x > 0:
            if y > 0:
                if z > 0:
                    if mode == "a":
                        print("mode a")
                        result = x + y + z
                    elif mode == "b":
                        print("mode b")
                        result = x * y * z
                    elif mode == "c":
                        print("mode c")
                        result = x - y - z
                    else:
                        result = 0
                else:
                    result = -1
            else:
                result = -2
        else:
            result = -3
    else:
        result = None
    return result


def run_cmd(user_input):
    # Security issue: shell injection
    os.system("echo " + user_input)
    subprocess.call(user_input, shell=True)


def divide(a, b):
    try:
        return a / b
    except:  # noqa: E722 — bare except is intentional bad code for testing
        pass


PASSWORD = "hardcoded_password_123"  # hardcoded secret
