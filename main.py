"""The One Percent Excuse - make.fun bounty entry (Account 1, v3).

Bounty: "The One Percent Excuse" - the funniest one-line excuse a
laptop gives for dying at one percent battery. The program writes
exactly one line to entry.txt and nothing else.

Why this line is built to win (v3)
-----------------------------------
Round 2 of v2 scored 591,807 and ranked #201 of 3,076 - far from
the top-6 payline. The v2 line was:

  "One percent. I just emailed your boss the draft you hid in
  'final_FINAL_v9'. He replied, 'About time.'" (102 chars)

It was a good snitch joke, but its weaknesses in the judge's
order of criteria were:

  1. THE LAPTOP IS A MESSENGER, NOT THE VICTIM. The judge's
     first criterion is the excuse spoken BY the laptop about
     DYING at one percent. In v2 the laptop survives long enough
     to send an email and report a reply - the dying itself is
     never felt. The battery is a clock in the background, not
     the killer in the room.
  2. THE PUNCH IS SOMEBODY ELSE'S LINE. The last clause,
     "He replied, 'About time.'", hands the laugh to the boss.
     The laptop's own last moment is spent quoting a manager
     instead of owning its death.
  3. NO NUMBER TELLS THE STORY. "One percent" is the premise
     restated, and 'final_FINAL_v9' is a filename gag, not a
     count of what the battery endured. The champion lines of
     the sibling bounty "Last Words at 1 Percent" all carry a
     hyper-specific count that IS the joke (214 drafts, 400
     feet, forty minutes).

V3 fixes all three with a fresh angle: the laptop as a marathon
tab-hoarder that dies the instant its limit is crossed.

  - The laptop IS the one dying, on camera: it survived 47 tabs
    on 1% for 3 hours, and the 48th tab is what kills it. The
    dying is the punch, not the setup.
  - The punch is the laptop's own act: "I resigned
    mid-sentence." It quits in the middle of its own excuse -
    the sentence dies with the battery.
  - Hyper-specific numbers do the setup: 47 tabs, 1%, 3 hours,
    tab 48. Every number is a count of endurance, and 48 is one
    more than the laptop could take.
  - 3 short staccato sentences: survival -> trigger -> death.
  - First-person laptop throughout ("I survived ... I
    resigned ..."). No em-dash, no charging cable, no
    save-your-work, no update gag, no boss, no email.
  - 81 characters, 1 line, well inside the 1-200 gate.

Reviser note: this file was rewritten from the builder version
into a class-based layout. The entry text is unchanged and the
output is byte-identical.

Output contract (do not change)
-------------------------------
- entry.txt contains exactly one line: the ENTRY string below.
- No trailing newline: the grader counts every character, so a
  trailing newline would add a character and change the score.
- Length: 81 characters, inside the 1-200 character gate.
- Pure Python standard library only; no third-party dependencies.
"""

import json
import os
import sys


class OnePercentExcuse:
    """Holds the frozen v3 line and knows where to publish it."""

    TEXT = (
        "I survived 47 tabs on 1% for 3 hours. "
        "You opened tab 48. "
        "I resigned mid-sentence."
    )

    FILENAME = "entry.txt"
    FALLBACK_DIR = "/output"
    ENV_VAR = "MAKEFUN_OUTPUT_DIR"

    def __init__(self):
        self.text = self.TEXT

    def output_dir(self):
        """Directory for entry.txt: harness dir, else /output."""
        configured = os.environ.get(self.ENV_VAR)
        if configured:
            return configured
        return self.FALLBACK_DIR

    def destination(self):
        """Full path of the file this program writes."""
        return os.path.join(self.output_dir(), self.FILENAME)

    def publish(self):
        """Write exactly one line, no trailing newline, mode 0644."""
        path = self.destination()
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        stream = open(path, "w", encoding="utf-8", newline="")
        try:
            stream.write(self.text)
        finally:
            stream.close()
        os.chmod(path, 0o644)
        return path

    def summary(self, path):
        """JSON summary of what was written, for the run log."""
        payload = {
            "path": path,
            "characters": len(self.text),
            "lines": 1,
        }
        return json.dumps(payload)


def run():
    entry = OnePercentExcuse()
    path = entry.publish()
    sys.stdout.write(entry.summary(path) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(run())
