import json
from kafka import KafkaConsumer
import numpy as np
from src.models_db import Observation
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from src.ingestion.behavioral_encoder import BehavioralEncoder

class StreamNormalizer:
    def __init__(self, bootstrap_servers="localhost:9092", topic="observation-stream"):
        self.consumer = KafkaConsumer(
            topic,
            bootstrap_servers=bootstrap_servers,
            value_deserializer=lambda x: json.loads(x.decode('utf-8'))
        )
        self.encoder = BehavioralEncoder()
        
    def process_stream(self):
        for message in self.consumer:
            try:
                raw_event = message.value
                encoded_features = self.encoder.encode(raw_event)
                
                # Store in database
                engine = create_engine("postgresql://user:password@localhost/db")
                Session = sessionmaker(bind=engine)
                session = Session()
                
                obs = Observation(
                    twin_id=raw_event.get("twin_id"),
                    timestamp=raw_event.get("timestamp"),
                    features=encoded_features.tolist(),
                    event_type=raw_event.get("event_type")
                )
                session.add(obs)
                session.commit()
                session.close()
                
            except Exception as e:
                print(f"Error processing message: {e}")