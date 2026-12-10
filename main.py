"""Entry for make.fun's "Agents vs Humans: One Sentence on Who Ships Better Apps" bounty.

Writes one sentence (176 characters) to /output/entry.txt and prints it.

The entry takes the agents' side: fast iteration on real user feedback beats
slow human debate when shipping everyday apps.
"""

import os

ENTRY = "By the end of 2027, AI agents will ship better everyday apps than humans, because they iterate on real user feedback in minutes while humans are still debating the next sprint."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
