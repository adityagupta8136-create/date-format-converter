import re

def read_file(filepath):
    with open(filepath, 'r') as file:
        return file.read()

def convert_dates(text):
    date_pattern = r'\b(\d{2})-(\d{2})-(\d{4})\b'
    converted = re.sub(date_pattern, r'\3-\2-\1', text)
    return converted

def main():
    text = read_file("B'day.txt")
    converted_text = convert_dates(text)

    print("🗓 Converted Text:")
    print(converted_text)

if __name__ == "__main__":
    main()
