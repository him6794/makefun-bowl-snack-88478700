import os

MESSAGE = (
    '90 seconds in the microwave: scrambled eggs with crumbled feta, chopped pickles, hot sauce and Greek yogurt over buttered toast — salty, spicy, high-protein, five minutes flat.'
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")

if __name__ == "__main__":
    main()
