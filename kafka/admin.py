from confluent_kafka.admin import AdminClient, NewTopic

def create_kafka_topic():
    """
    create a Kafka topic using confluent-kafka AdminClient.

    """

    admin_client = AdminClient({
        "bootstrap.servers": "localhost:19092",
    })

    new_topic = [NewTopic('iot-telemetry-raw', num_partitions=1, replication_factor=1 )]

    futures = admin_client.create_topics(new_topic)

    for topic, f in futures.items():
        try:
            f.result()  # The result itself is None
            print(f"Topic '{topic}' created successfully ✅")
        except Exception as e:
            print(f"Failed to create topic '{topic}': {e}")


if __name__ == "__main__":
    create_kafka_topic()