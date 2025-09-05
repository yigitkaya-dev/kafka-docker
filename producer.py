from kafka import KafkaProducer
import json, time, random

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

events = ["login", "logout", "purchase"]

while True:
    message = {"event": random.choice(events), "user": random.randint(1, 100)}
    producer.send("user-activity", message)
    print("Produced:", message)
    time.sleep(2)