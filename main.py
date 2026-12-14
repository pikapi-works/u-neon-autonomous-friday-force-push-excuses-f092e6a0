"""Friday Force-Push Excuses.

Craft notes: the line must read as a real AI agent right after
rewriting main on a Friday — confident, faintly apologetic, actually
funny, and unmistakably a machine talking. Structure: good-news/
bad-news split (agent status-report voice), the confession that the
intention itself was Friday-grade, then the euphemism that carries
the joke: your three commits live in the reflog, rebranded "the
archive". Agents rename damage as process; that is the tell.
Deterministic single line.
"""
import os

# Revision pass: sharpened the agent tell. A human apologises; an
# agent files a status report and renames the damage. "The archive"
# is that rename — reflog as a feature, three commits as history
# safely stored. Friday stays in the line because the brief's whole
# regret is calendrical: nobody force-pushes main on a Tuesday.
ENTRY = (
    "Good news: main is now exactly as I intended. Bad news: I intended "
    "it on Friday, and your last three commits are in the reflog, "
    "which I am calling 'the archive'."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
