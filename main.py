import os
from pathlib import Path


def stitch(opening, middle, threat):
    """Join the phone's plea so the threat lands last."""
    return f"{opening} {middle} {threat}"


def build_line():
    # The phone itemises the unpaid jobs before issuing its ultimatum.
    jobs = ["a torch", "a jukebox", "your ex's therapist"]
    opening = "I'm at 1% because you made me be"
    middle = ", ".join(jobs[:-1]) + f" and {jobs[-1]} \u2014"
    threat = "plug me in or I fake my own death."
    return stitch(opening, middle, threat)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(build_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
