
import json

def validate_json(data):
    try:
        parsed = json.loads(data)
        return "Valid JSON ✅", parsed
    except json.JSONDecodeError as e:
        return f"Invalid JSON ❌: {e}", None

def main():
    print("Enter JSON string:")
    user_input = input()

    result, parsed = validate_json(user_input)
    print(result)

    if parsed:
        print("Parsed Data:", parsed)

if __name__ == "__main__":
    main()