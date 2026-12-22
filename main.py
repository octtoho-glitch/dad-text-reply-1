import os

# Text from Dad: two orders, one forgiving, one mechanical.
# Draft note: call your mother is the dad opener nobody argues with.
# Check your oil is the unsolicited advice that follows for free.
# The engine refusing to forgive is the blunt closer.
# Signed Dad, because real dads sign their texts.
# Revision: kept it short enough to read like one real text.
TEXT = (
    "Call your mother, then check your oil — she'll forgive a late "
    "call, the engine won't. Dad"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
