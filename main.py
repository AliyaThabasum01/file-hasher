from hasher import calculate_hash

print("=" * 40)
print("🔒 File Hasher")
print("=" * 40)

file_path = input("Enter file path: ")

try:
    file_hash = calculate_hash(file_path)

    print("\nSHA-256 Hash:")
    print(file_hash)

except FileNotFoundError:
    print("\n❌ File not found!")

except Exception as e:
    print("\nError:", e)
