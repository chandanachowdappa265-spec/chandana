raw_logs = ["ID01", "ID02", "ID01", "ID05", "ID02", "ID08", "ID01"]

unique_users = set(raw_logs)

check_id = "ID05" in unique_users

original_count = len(raw_logs)
unique_count = len(unique_users)


print("Unique User IDs:", unique_users)
print("Is 'ID05' in unique_users?:", check_id)

print("\nCount Comparison:")
print("Total लॉग entries (raw list):", original_count)
print("Unique users (set):", unique_count)
print("Duplicates removed:", original_count - unique_count)
