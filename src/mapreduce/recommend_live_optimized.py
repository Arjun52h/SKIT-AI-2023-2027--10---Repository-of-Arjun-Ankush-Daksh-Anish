
import csv
from collections import defaultdict, Counter

INPUT_FILE = "output/combined_live_weighted_scores.tsv"
OUTPUT_FILE = "output/live_top5_recommendations_optimized.csv"

TARGET_USER = "shopsmart_1"
TOP_NEIGHBORS = 20
TOP_RECOMMENDATIONS = 5


def read_target_products():
    """Pass 1: Load only the target user's products."""
    target_products = {}

    with open(INPUT_FILE, "r", newline="") as file:
        for line in file:
            parts = line.strip().split("\t")
            if len(parts) != 3:
                continue

            user_id, product_id, score = parts

            if user_id == TARGET_USER:
                target_products[product_id] = float(score)

    return target_products


def find_candidate_users(target_products):
    """Pass 2: Find users who interacted with target products."""
    candidates = set()

    with open(INPUT_FILE, "r", newline="") as file:
        for line in file:
            parts = line.strip().split("\t")
            if len(parts) != 3:
                continue

            user_id, product_id, score = parts

            if user_id != TARGET_USER and product_id in target_products:
                candidates.add(user_id)

    return candidates


def load_candidate_histories(candidate_users):
    """Pass 3: Load complete histories of candidate users only."""
    user_products = defaultdict(dict)

    with open(INPUT_FILE, "r", newline="") as file:
        for line in file:
            parts = line.strip().split("\t")
            if len(parts) != 3:
                continue

            user_id, product_id, score = parts

            if user_id in candidate_users:
                user_products[user_id][product_id] = float(score)

    return user_products


def main():
    print("OPTIMIZED LIVE RECOMMENDATION ENGINE")
    print("=" * 45)

    seen_products = read_target_products()

    if not seen_products:
        print(f"No interaction history found for {TARGET_USER}")
        return

    print("Target products:", len(seen_products))

    candidate_users = find_candidate_users(seen_products)
    print("Candidate users found:", len(candidate_users))

    user_products = load_candidate_histories(candidate_users)

    target_set = set(seen_products)
    similarities = []

    for user_id, products in user_products.items():
        other_set = set(products)
        common = target_set.intersection(other_set)
        union = target_set.union(other_set)

        if not common or not union:
            continue

        similarity = len(common) / len(union)

        unseen_products = other_set - target_set
        if unseen_products:
            similarities.append((user_id, similarity))

    similarities.sort(key=lambda x: x[1], reverse=True)
    top_neighbors = similarities[:TOP_NEIGHBORS]

    print("Similar users found:", len(similarities))
    print("Top neighbors selected:", len(top_neighbors))

    recommendation_scores = Counter()

    for user_id, similarity in top_neighbors:
        for product_id, score in user_products[user_id].items():
            if product_id not in target_set:
                recommendation_scores[product_id] += score * similarity

    top_products = recommendation_scores.most_common(TOP_RECOMMENDATIONS)

    with open(OUTPUT_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["user_id", "rank", "product_id", "score"])

        for rank, (product_id, score) in enumerate(top_products, start=1):
            writer.writerow([TARGET_USER, rank, product_id, round(score, 6)])

    recommended_ids = {product_id for product_id, score in top_products}

    print("\nRecommendations generated:", len(top_products))
    print("Already-seen recommended products:", recommended_ids & target_set)
    print("Output:", OUTPUT_FILE)

    for rank, (product_id, score) in enumerate(top_products, start=1):
        print(f"{rank}. Product {product_id} | Score: {score:.6f}")


if __name__ == "__main__":
    main()
