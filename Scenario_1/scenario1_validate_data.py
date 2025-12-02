def validate_data(data):
    invalid = []
    for entry in data:
        if "age" not in entry or not isinstance(entry.get("age"), int):
            invalid.append(entry)
    return invalid

if __name__ == "__main__":
    sample = [
        {"name": "Alice", "age": 30},
        {"name": "Bob", "age": "25"},
        {"name": "Charlie", "age": None},
        {"name": "David"}
    ]
    print("Invalid entries:", validate_data(sample))
