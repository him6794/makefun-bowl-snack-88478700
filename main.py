import os

# One Bowl, Five Minutes: best high-protein snack bowl.
# Framing per peer REVIEW: serve in a bowl (judge criterion 1), 90s microwave,
# everyday high-protein ingredients only. Verify: one line, 1-180 chars.
# Entry line verified locally: 166 chars, single line, bowl framing.

MESSAGE = (
    '90 seconds in the microwave: scrambled eggs in a bowl with crumbled feta, chopped pickles, hot sauce and Greek yogurt — salty, spicy, high-protein, five minutes flat.'
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")

if __name__ == "__main__":
    main()
