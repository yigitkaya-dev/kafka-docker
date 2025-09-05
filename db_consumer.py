from kafka import KafkaConsumer
import psycopg2, json

# Connect to Postgres
conn = psycopg2.connect(
    dbname="kafka_events",
    user="yigit",
    password="secret",
    host="localhost",
    port="5432"
)
cursor = conn.cursor()

# Ensure table exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS user_events (
    id SERIAL PRIMARY KEY,
    event_type TEXT,
    user_id INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
""")
conn.commit()

# Kafka consumer
consumer = KafkaConsumer(
    "user-activity",
    bootstrap_servers="localhost:9092",
    value_deserializer=lambda v: json.loads(v.decode("utf-8"))
)

print("Listening for Kafka events...")

for msg in consumer:
    event = msg.value
    cursor.execute(
        "INSERT INTO user_events (event_type, user_id) VALUES (%s, %s)",
        (event["event"], event["user"])
    )
    conn.commit()
    print("Saved to DB:", event)
