import os

# Dog reviewer: heard everything, took the fries, kept the post.
# Four stars because loyalty is real even when privacy is not.
LINE = (
    "★★★★☆ She cries in the shower so I won't hear, then shares "
    "her fries like a bribe — I heard, I ate, and I guard that "
    "bathroom door like it's my job. Would rebook."
)

# Review stays one line, verdict included.
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
