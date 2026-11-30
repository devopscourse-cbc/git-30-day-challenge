from utils import format_name, timestamp

result = timestamp()
assert isinstance(result, str)
print(f"Timestamp: {result}")

assert format_name("Jane", "Doe") == "Jane Doe"
print("All utility tests passed")
