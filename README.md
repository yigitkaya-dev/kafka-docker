# Kafka User Activity Tracker 

## Explanation

This is a portfolio project designed to give a better understanding of Kafka fundementals. It is a real time event tracker using Kafka, Docker, and PostgreSQL. 

-- Producer: Python script that generates random user activities (login,logout,purchase)
-- Kafka: Main stream of info coming from producer under "user-activity" topic 

-- Consumers: 
    - consumer.py: Reads and Prints the events sent from producer. 
    - db_consumer.py: Pushes events into PostgreSQL, inside the Docker 

-- Visualization: 
    - visualize.py (creates a chart showing the even type frequency in the database)


## How to Run 

1. Start services: (this is to run docker/kafka in the background)
    docker compose up -d 

2. Install requirements: 
    pip install -r requirements.txt

3. Run the producer and consumer in two different terminals 
    py producer.py
    py consumer.py

4. Run database consumer 
    py db_consumer.py

5. To see visualization in the stored data (matplotlib)     
    py visualize.py
