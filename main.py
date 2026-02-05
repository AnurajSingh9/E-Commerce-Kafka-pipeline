import csv
import json
from kafka import KafkaProducer

BROKER = "localhost:9092"
TOPIC = "orders"
CSV_PATH = "data/orders.csv"


def get_producer():
    return KafkaProducer(
        bootstrap_servers=BROKER,
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
        retries=3
    )

def publish_orders():
    producer = get_producer()
    count = 0

    with open(CSV_PATH) as f:
        reader = csv.DictReader(f)

        for order in reader:
            producer.send(TOPIC, order)
            count += 1

    producer.flush()
    print(f"Published {count} orders to Kafka topic '{TOPIC}'")


def main():
    publish_orders()


if __name__ == "__main__":
    main()
