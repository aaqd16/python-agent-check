"""Check a single working directory, keeping the extra tests separate."""
import argparse
import sys
import unittest
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=["payments", "intervals"])
    parser.add_argument("folder", nargs="?", type=Path, help="Folder containing the proposed solution")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    work = args.folder or root / args.task
    if not work.is_dir():
        parser.error(f"No such directory: {work}")
    sys.path.insert(0, str(work.resolve()))
    suite = unittest.defaultTestLoader.discover(str(root / "checks"), f"check_{args.task}.py")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    passed = result.testsRun - len(result.failures) - len(result.errors) - len(result.skipped)
    print(f"{args.task}: {passed}/{result.testsRun}")
    return 0 if result.wasSuccessful() and passed == 4 else 1


if __name__ == "__main__":
    raise SystemExit(main())
