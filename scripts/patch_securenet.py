"""
PlatformIO pre-build script: apply CrossPoint's FreeInk SDK SecureNet patch.

The patch backports two SDK commits (see its header). The script edits the
freeink-sdk working tree, skips a tree that already has the change and fails
the build when the pinned SDK no longer matches.
"""

Import("env")  # noqa: F821 (SCons-injected global)
import os
import subprocess

PROJECT_DIR = env["PROJECT_DIR"]  # noqa: F821
SDK_DIR = os.path.join(PROJECT_DIR, "freeink-sdk")
PATCH = os.path.join(PROJECT_DIR, "scripts", "securenet_patches", "0001-skip-oversized-csp-header.patch")


def git_apply(*args):
    return subprocess.run(["git", "apply", *args, PATCH], cwd=SDK_DIR, capture_output=True, text=True)


if git_apply("--check", "--reverse").returncode != 0:
    result = git_apply()
    if result.returncode != 0:
        raise SystemExit("ERROR: SecureNet patch does not apply to freeink-sdk:\n" + result.stderr)
    print("Applied SecureNet patch")
