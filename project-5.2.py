def identify_type(value):
    match value:
        case int():
            return f"Type: Integer | Value: {value}"
        case float():
            return f"Type: Float | Value: {value}"
        case list():
            return f"Type: List | Length: {len(value)} | Contents: {value}"
        case dict():
            return f"Type: Dictionary | Keys: {list(value.keys())}"
        case str():
            return f"Type: String | Length: {len(value)} | Value: {value}"
        case _:
            return "Unknown data type"


print(identify_type(25))
print(identify_type(3.75))
print(identify_type([1, 2, 3]))
print(identify_type({"a": 1, "b": 2}))
print(identify_type("Hello World"))
