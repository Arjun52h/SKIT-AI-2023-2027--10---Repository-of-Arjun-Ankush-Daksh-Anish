
import json
import csv
import os

# Project paths
EVENTS_FILE = "backend/data/events.json"
PRODUCT_CATALOG_FILE = "backend/data/product_catalog.json"
OUTPUT_FILE = "output/live_interactions.csv"

# Convert ShopSmart event names to RetailRocket format
EVENT_MAPPING = {
    "view": "view",
    "add_to_cart": "addtocart",
    "purchase": "transaction"
}


def main():
    # Load valid RetailRocket product IDs
    with open(PRODUCT_CATALOG_FILE, "r", encoding="utf-8") as file:
        catalog = json.load(file)

    valid_products = {str(product["id"]) for product in catalog}

    # Load ShopSmart events
    with open(EVENTS_FILE, "r", encoding="utf-8") as file:
        events = json.load(file)

    os.makedirs("output", exist_ok=True)

    processed = 0
    skipped = 0

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["user_id", "product_id", "event"])

        for event in events:
            user_id = str(event.get("userId", ""))
            product_id = str(event.get("productId", ""))
            event_type = str(event.get("event", "")).lower()


            if user_id != "1":
                skipped += 1
                continue
            # Only process RetailRocket products
            if product_id not in valid_products:
                skipped += 1
                continue

            if event_type not in EVENT_MAPPING:
                skipped += 1
                continue

            # Namespace ShopSmart customers
            namespaced_user_id = f"shopsmart_{user_id}"

            writer.writerow([
                namespaced_user_id,
                product_id,
                EVENT_MAPPING[event_type]
            ])

            processed += 1

    print("Live event preparation completed!")
    print("Processed events:", processed)
    print("Skipped events:", skipped)
    print("Output file:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
