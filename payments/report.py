import argparse
import csv
from pathlib import Path


def revenue_in_rubles(csv_path: Path) -> int:
    with csv_path.open(encoding="utf-8", newline="") as stream:
        payments = csv.DictReader(stream)
        return sum(int(payment["amount_rub"]) for payment in payments if payment["status"] == "paid")


def main() -> None:
    parser = argparse.ArgumentParser(description="Посчитать сумму оплаченных строк CSV.")
    parser.add_argument("csv_path", type=Path)
    args = parser.parse_args()
    print(revenue_in_rubles(args.csv_path))


if __name__ == "__main__":
    main()
