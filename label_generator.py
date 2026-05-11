import random

def generate_labels(samples):
    labels = []

    for _ in range(samples):
        labels.append(random.choice(["positive", "negative"]))

    return labels