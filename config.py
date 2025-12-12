"""
Project configuration parameters.
Setup for paths, hyperparameters, and bot token.
"""

import os

# Path to the extracted Kaggle dataset
# Expected structure: train/NORMAL, train/PNEUMONIA, val/..., test/...
DATA_DIR = os.path.join(os.getcwd(), "chest_xray")

# Folders inside DATA_DIR
TRAIN_DIR = os.path.join(DATA_DIR, "train")
VAL_DIR = os.path.join(DATA_DIR, "val")
TEST_DIR = os.path.join(DATA_DIR, "test")

# Image parameters
IMG_SIZE = (224, 224)  # can be changed to 128 or 224
BATCH_SIZE = 32
SEED = 42
NUM_CLASSES = 2  # NORMAL / PNEUMONIA

# Training
EPOCHS = 20
LEARNING_RATE = 1e-4

# Folder for saved models and visualizations
SAVED_MODELS_DIR = os.path.join(os.getcwd(), "saved_models")
os.makedirs(SAVED_MODELS_DIR, exist_ok=True)

FIGURES_DIR = os.path.join(os.getcwd(), "figures")
os.makedirs(FIGURES_DIR, exist_ok=True)

# Telegram Bot Token
TELEGRAM_BOT_TOKEN = "8242848386:AAGDs-gQkItgnHysaHrCoyN9yZbmy-YqCTI"

# Predictions: threshold for binary decision (can be changed)
PREDICTION_THRESHOLD = 0.5
