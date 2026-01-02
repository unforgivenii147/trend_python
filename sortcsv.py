import csv
import pathlib
import sys


def sort_csv_by_size(filename) -> None:
    # Read the CSV file
    with pathlib.Path(filename).open(newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)  # Save the header
        rows = list(reader)

    # Sort rows by the 'size' column (index 1), converting to int
    rows.sort(key=lambda x: int(x[1]))

    # Write back to the same file
    with pathlib.Path(filename).open('w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(header)
        writer.writerows(rows)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print(f'Usage: python {sys.argv[0]} <filename>')
        sys.exit(1)
    fname = sys.argv[1]
    sort_csv_by_size(fname)
    print(f"Sorted '{fname}' by size successfully.")
