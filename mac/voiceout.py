#!/usr/bin/env python3
"""voiceout moved on 7.12.2026 to MANTRA_VOICE/tools/voiceout.py (stage 3 of the one voice, MANTRA_MANIFEST
modules/voice-unified.md). This file only forwards there, so older callers (Voice Engine (Mantra) v46 reads this path)
keep working. The Android app it was written for (port 8720) is retired."""
import os, runpy
NEW = os.path.expanduser("~/Developer/MANTRA_VOICE/tools/voiceout.py")
if __name__ == "__main__":
    runpy.run_path(NEW, run_name="__main__")
else:
    globals().update({k: v for k, v in runpy.run_path(NEW).items() if not k.startswith("__")})
