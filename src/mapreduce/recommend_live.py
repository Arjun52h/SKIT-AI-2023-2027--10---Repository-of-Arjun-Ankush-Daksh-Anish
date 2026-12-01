
from collections import defaultdict, Counter
import csv
import os

INPUT_FILE = "output/combined_live_weighted_scores.tsv"
OUTPUT_FILE = "output/live_top5_recommendations.csv"

TARGET_USER = "shopsmart_1"
TOP_N = 5
SIMILAR_USERS_LIMIT = 20

user_products = defaultdict(dict)
product_users = defaultdict(dict)

# Load historical and live weighted interactions
with open(INPUT_FILE, "r", encoding="utf-8") as file:
    for line in file:
        parts = line.strip().split("\t")

        if len(parts) != 3:
            continue

        user_id, product_id, score = parts

        try:
            score = int(score)
        except ValueError:
            continue

        user_products[user_id][product_id] = score
        product_users[product_id][user_id] = score

print("Total users loaded:", len(user_products))
print("Total products loaded:", len(product_users))

if TARGET_USER not in user_products:
    raise ValueError(f"User {TARGET_USER} not found")

seen_products = user_products[TARGET_USER]

similar_users = Counter()

# Find users who interacted with common products
for product_id in seen_products:
    for other_user in product_users[product_id]:
        if other_user != TARGET_USER:
            similar_users[other_user] += 1

# Calculate Jaccard similarity

# Calculate Jaccard similarity
similarities = []

for other_user, common_count in similar_users.items():
    other_products = user_products[other_user]

    # Exclude users who have no unseen products to recommend
    unseen_products = set(other_products) - set(seen_products)

    if not unseen_products:
        continue

    union_count = (
        len(seen_products)
        + len(other_products)
        - common_count
    )

    similarity = common_count / union_count

    if similarity > 0:
        similarities.append((other_user, similarity))


similarities.sort(key=lambda x: x[1], reverse=True)

top_similar_users = similarities[:SIMILAR_USERS_LIMIT]

print("\nTop similar user details:")

for other_user, similarity in top_similar_users:
    products = user_products[other_user]
    unseen = set(products) - set(seen_products)

    print(
        "User:", other_user,
        "| Products:", len(products),
        "| Unseen products:", len(unseen),
        "| Similarity:", round(similarity, 4)
    )

print("Similar users found:", len(similarities))
print("Top similar users selected:", len(top_similar_users))

# Generate candidate recommendations
candidates = defaultdict(float)

for other_user, similarity in top_similar_users:
    for product_id, score in user_products[other_user].items():
        if product_id not in seen_products:
            candidates[product_id] += score * similarity

top_products = sorted(
    candidates.items(),
    key=lambda x: x[1],
    reverse=True
)[:TOP_N]

# Verify that recommendations are not already seen
seen_product_ids = set(seen_products.keys())
recommended_ids = {product_id for product_id, score in top_products}

print("\nRecommendation Verification:")
print("Target user's seen products:", len(seen_product_ids))
print("Recommended products already seen:", recommended_ids & seen_product_ids)

if recommended_ids & seen_product_ids:
    print("WARNING: Some recommended products were already seen!")
else:
    print("SUCCESS: All recommended products are unseen!")

# Save recommendations separately
os.makedirs("output", exist_ok=True)

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["user_id", "rank", "product_id", "score"])

    for rank, (product_id, score) in enumerate(top_products, start=1):
        writer.writerow([
            TARGET_USER,
            rank,
            product_id,
            round(score, 4)
        ])

print("\nLive recommendations generated!")
print("Target user:", TARGET_USER)
print("Recommendations:", len(top_products))
print("Output:", OUTPUT_FILE)
