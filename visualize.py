import psycopg2
import matplotlib.pyplot as plt

# Connect to Postgres
conn = psycopg2.connect(
    dbname="kafka_events",
    user="yigit",
    password="secret",
    host="localhost",
    port="5432"
)
cursor = conn.cursor()

# Query event counts
cursor.execute("""
    SELECT event_type, COUNT(*) 
    FROM user_events 
    GROUP BY event_type;
""")
results = cursor.fetchall()

# Close DB connection
cursor.close()
conn.close()

# Prepare data for plotting
events = [row[0] for row in results]
counts = [row[1] for row in results]

# Plot
plt.bar(events, counts, color=["blue", "green", "red"])
plt.xlabel("Event Type")
plt.ylabel("Count")
plt.title("User Events in Kafka → Postgres")
plt.show()
