from kafka import KafkaConsumer
import json

TOPIC = "orders"
BOOTSTRAP_SERVERS = "localhost:9092"

def main():
    print("Starting Kafka consumer...")

    consumer = KafkaConsumer(
        TOPIC,
        bootstrap_servers=BOOTSTRAP_SERVERS,
        value_deserializer=lambda x: json.loads(x.decode("utf-8")),
        auto_offset_reset="earliest",
        enable_auto_commit=True,
        group_id="orders-consumer-group"
    )

    for message in consumer:
        order = message.value
        print(f"Received order -> {order}")


if __name__ == "__main__":
    main()
