"""Main entry point for the pothole detection project."""

from scripts.train_model import train
from scripts.detect_from_video import detect_video


def main():
    print("Pothole detection project entry point.")
    print("Use scripts/train_model.py or scripts/detect_from_video.py.")


if __name__ == "__main__":
    main()
