import sys
from pathlib import Path

# Final candidate, picked over the soup scenic-tour draft and a
# merry-go-round lasagna variant: it names both facts head-on (no heat,
# still spinning), speaks in the appliance's own voice, and lands its
# punch on the beep -- the sound of a job proudly not done.
ENTRY = (
    "I quit heating to chase my true calling: spinning cold burritos "
    "in circles and beeping like I accomplished something."
)


def main() -> None:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
