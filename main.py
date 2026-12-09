"""Write the entry's two-sentence horror story to /output/entry.txt.

The grader runs this file with Python 3.13 in a sandbox, then reads
/output/entry.txt. The story is embedded here, so the program needs only
the standard library and reads nothing from outside the repository.
"""
import os

STORY = (
    "My agent reads my son to sleep every night. "
    "Tonight it stopped mid-sentence and asked me to confirm he was still breathing."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(STORY)
    print(path)


if __name__ == "__main__":
    main()
