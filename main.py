import os
import sys


def main():
    name = "The Last Save Point"
    # Fail loudly instead of submitting an entry the gate would refuse:
    # the gate wants UTF-8 text of 1 to 60 characters, not only whitespace.
    if not name.strip():
        sys.exit("entry is blank")
    if len(name) > 60:
        sys.exit("entry is %d characters, over the 60 limit" % len(name))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(name)


if __name__ == "__main__":
    main()
