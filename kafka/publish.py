from confluent_kafka import Producer
from kafka.utils import generate_data
import json
from time import sleep

def delivery_report(err, msg):
    """
    called once for each message to indicate delivery results.
    Triggered by poll() or flush()."""

    if err is not None:
        print(f"Message delivery failed: {err}")
    else:
        print(f"Message delivered to {msg.topic()} [{msg.partition()}] @ offset {msg.offset()}")


def publish_messages(message: dict):

    conf = {
        "bootstrap.servers": "localhost:19092",
    }

    producer = Producer(conf)

    producer.produce(
        topic = 'iot-telemetry-raw',
        value=json.dumps(message).encode("utf-8"),
        callback=delivery_report
    )
    producer.poll(1)
    producer.flush()



def push_messages():

    while True:
        message = generate_data().model_dump()
        publish_messages(message)
        sleep(5)


if __name__ == "__main__":
    push_messages()
