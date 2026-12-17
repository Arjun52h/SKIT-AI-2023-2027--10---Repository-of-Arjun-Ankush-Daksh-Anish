
from collections import defaultdict, Counter
import csv
import os

INPUT_FILE = "output/combined_live_weighted_scores.tsv"
OUTPUT_FILE = "output/multi_user_test_recommendations.csv"

TEST_USERS = [
    "1",
    "1000306",
    "shopsmart_1",
    "unknown_test_user"
]

TOP_N = 5
SIMILAR_USERS_LIMIT = 20

user_products = defaultdict(dict)
product_users = defaultdict(dict)

# Load interactions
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


def generate_recommendations(target_user):

    if target_user not in user_products:
        return [], "NO INTERACTION HISTORY"

    seen_products = user_products[target_user]
    similar_users = Counter()

    for product_id in seen_products:
        for other_user in product_users[product_id]:
            if other_user != target_user:
                similar_users[other_user] += 1

    similarities = []

    for other_user, common_count in similar_users.items():
        other_products = user_products[other_user]

        unseen = set(other_products) - set(seen_products)

        if not unseen:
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

    top_users = similarities[:SIMILAR_USERS_LIMIT]

    candidates = defaultdict(float)

    for other_user, similarity in top_users:
        for product_id, score in user_products[other_user].items():
            if product_id not in seen_products:
                candidates[product_id] += score * similarity

    recommendations = sorted(
        candidates.items(),
        key=lambda x: x[1],
        reverse=True
    )[:TOP_N]

    if not recommendations:
        return [], "NO RECOMMENDATIONS FOUND"

    return recommendations, "SUCCESS"


# Test all selected customers

# Test all selected customers
results = []

print("MULTI-USER RECOMMENDATION TEST")
print("=" * 45)

for user in TEST_USERS:

    recommendations, status = generate_recommendations(user)

    seen_products = set(user_products.get(user, {}).keys())

    recommended_products = {
        product_id for product_id, score in recommendations
    }

    already_seen = recommended_products & seen_products

    interaction_count = len(seen_products)

    print("\nUser:", user)
    print("Interactions:", interaction_count)
    print("Status:", status)
    print("Recommendations:", len(recommendations))

    if recommendations:
        if already_seen:
            print("Validation: FAILED", already_seen)
        else:
            print("Validation: PASSED")
    else:
        print("Validation: NOT APPLICABLE (no recommendations)")

    for rank, (product_id, score) in enumerate(recommendations, 1):
        results.append([
            user,
            interaction_count,
            status,
            rank,
            product_id,
            round(score, 4)
        ])


# Save results separately
os.makedirs("output", exist_ok=True)

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "user_id",
        "interaction_count",
        "status",
        "rank",
        "product_id",
        "score"
    ])

    writer.writerows(results)

print("\n" + "=" * 45)
print("Multi-user testing completed!")
print("Users tested:", len(TEST_USERS))
print("Total recommendations:", len(results))
print("Output:", OUTPUT_FILE)
