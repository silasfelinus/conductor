"""Console creation policy for unattended Windows relay children."""
import os
import subprocess


def background_creation_flags(platform=None):
    """Hide the child console without detaching or changing pipe ownership.

    Non-Windows subprocesses must receive zero creation flags. The numeric
    fallback is the Win32 CREATE_NO_WINDOW value, allowing portable tests.
    """
    if (os.name if platform is None else platform) != "nt":
        return 0
    return getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
