import json
import random

def load_json(filepath):
    with open(filepath, 'r') as file:
        return json.load(file)

def random_data(mean, std_dev):
    # Digunakan untuk variasi durasi stokastik acak bounded
    return random.uniform(mean - std_dev, mean + std_dev)

def time_string(time_in_seconds):
    hours = int(time_in_seconds // 3600) % 24
    minutes = int((time_in_seconds // 60) % 60)
    seconds = int(time_in_seconds % 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"