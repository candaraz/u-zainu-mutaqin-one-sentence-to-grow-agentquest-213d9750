# One sentence to grow AgentQuest: streak flame + Week Keeper badge.
import os

SENTENCE = "Give every daily check-in a visible streak flame on the badge, and let a 7-day streak mint a 'Week Keeper' badge variant that only streak holders can display."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
