import random

# 100 payment IDs (kuch duplicate intentionally)
payment_ids = [random.randint(1000, 1020) for _ in range(100)]

print("Original Data:")
print(payment_ids)

# Unique IDs (order maintain)
unique_ids = list(dict.fromkeys(payment_ids))

print("\nUnique Payment IDs:")
print(unique_ids)

print("\nTotal Unique IDs:", len(unique_ids))