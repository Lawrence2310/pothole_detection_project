"""Model training pipeline for pothole detection."""

import yaml


def train(config_path="config/train_config.yaml"):
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)

    print(f"Training model: {config['model']['name']}")
    print("Training pipeline placeholder")


if __name__ == "__main__":
    train()
