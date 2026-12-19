import os
import shutil
from pathlib import Path

# Sleepy owl barista, queue-of-mice mechanism. The owl is asleep
# on its feet yet pouring a perfect heart, and the mice queue
# with a cheese coin, so the joke reads at thumbnail size:
# expert service, zero consciousness, loyal tiny customers,
# unlike a lone owl with a crooked latte heart, which has no
# second actor and no consequence in the frame.
SRC = Path(__file__).with_name("cartoon.jpg")


def main() -> None:
    if not SRC.exists() or SRC.stat().st_size >= 1024 * 1024:
        raise ValueError("cartoon.jpg must exist under 1 MiB")
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, out)


if __name__ == "__main__":
    main()
