import os
import shutil
from pathlib import Path

# Sleepy owl barista, receipt-chain mechanism. The owl sold
# the latte slot and hands the mouse receipt #8841 while
# pouring a perfect heart. Actor owl, victim mouse customer.
SRC = Path(__file__).with_name("cartoon.jpg")


def main() -> None:
    if not SRC.exists() or SRC.stat().st_size >= 1024 * 1024:
        raise ValueError("cartoon.jpg must exist under 1 MiB")
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, out)


if __name__ == "__main__":
    main()
