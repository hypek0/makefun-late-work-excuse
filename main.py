import os

# The humour hinges on authority flipping into embarrassment:
# the scheduler is the one person who cannot blame a bad shift.
# Counting each repeated promise and naming the cash handed over
# makes the excuse feel like a receipt rather than a vague sorry.
# Ending on his job title reframes every earlier detail as self-inflicted.
LINE = "LateAgain — the roster app that apologises for you: Pak Dedi, I told Rani 'five minutes' 9 times at 6:40, paid 50k, and I write the roster. Download free."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
