from loader import load_csv
from parser import parse_query
from engine import execute_query

def print_result(rows):
    if not rows:
        print("No results found")
        return

    headers = rows[0].keys()
    print(" | ".join(headers))
    print("-" * 40)

    for row in rows:
        print(" | ".join(str(v) for v in row.values()))

def main():
    print("Mini SQL Engine")
    print("Type 'exit' to quit")

    file_path = input("Enter CSV file path: ")
    data = load_csv(file_path)

    while True:
        query = input("SQL> ")
        if query.lower() in ["exit", "quit"]:
            break

        try:
            parsed = parse_query(query)
            result = execute_query(data, parsed)
            print_result(result)
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()
