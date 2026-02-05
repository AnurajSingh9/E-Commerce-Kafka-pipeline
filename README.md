# Real-Time E-commerce Streaming Pipeline

An end-to-end real-time data engineering pipeline built using Kafka, Python, and Docker.

---

## Architecture

CSV --> Producer --> Kafka --> Consumer

---

## Tech Stack

- Python
- Apache Kafka
- Docker & Docker Compose

---

## Features

- Generates 10,000+ synthetic orders
- Streams events to Kafka
- Real-time consumer processing
- Fully containerized setup

---

## Project Structure

ecommerce-pipeline/
|--- generate_orders.py
|--- main.py
|--- consumer.py
|--- docker-compose.yml
|--- requirements.txt
|--- .gitignore
|--- README.md
|--- data/

---

## Setup

pip install -r requirements.txt
docker compose up -d


---

## Run

Start consumer (continuous):

python consumer.py


Publish orders:

python main.py


---

## Sample Output

Received order --> {'order_id': 101, 'product': 'Shoes', 'price': 1200}

