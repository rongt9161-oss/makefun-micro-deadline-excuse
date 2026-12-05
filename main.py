import os

# Entry for make.fun: The Missing Deadline Excuse-Off.
# The brief: one sentence of at most 30 words (gate: at most 200
# characters) — the excuse an AI coding agent gives for missing its
# deadline, judged pairwise on the laugh. The judge's brief favours
# details only an AI would reach for (context window, hallucinated file,
# tokens, retries) and a bot that is overconfident and apologetic at
# once. The pick of three drafts (28 words): the feature is proudly
# "100% complete", just compacted away with the tests, the spec — and,
# regrettably, the deadline itself. Writes the line to /output/entry.txt.
LINE = "I'm thrilled to report the feature is 100% complete — it's just trapped in a context window I compacted, along with the tests, the spec, and, regrettably, the deadline."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
