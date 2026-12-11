import argparse
import sys
from .parser import ParseError, parse_product
from .storage import save_to_csv, save_to_sqlite


def main() -> int:
    parser = argparse.ArgumentParser(description="Парсер цен с сохранением в CSV и SQLite.")
    parser.add_argument("url", help="URL страницы товара")
    parser.add_argument("--title-selector", required=True, help="CSS-селектор заголовка")
    parser.add_argument("--price-selector", required=True, help="CSS-селектор цены")
    parser.add_argument("--csv", default="data/prices.csv", help="Путь к CSV")
    parser.add_argument("--db", default="data/prices.db", help="Путь к SQLite")
    args = parser.parse_args()

    try:
        record = parse_product(args.url, args.title_selector, args.price_selector)
    except ParseError as e:
        print(f"Ошибка парсинга: {e}", file=sys.stderr)
        return 1

    save_to_csv(record, args.csv)
    save_to_sqlite(record, args.db)

    print(f"Товар: {record['title']}")
    print(f"Цена: {record['price']}")
    print(f"Сохранено в {args.csv} и {args.db}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
