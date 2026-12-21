from pathlib import Path
import onnxruntime
import numpy as np
from PIL import Image


############################## CONFIGURABLE VARIABLES ##############################

# Hugging Face repositories
# Choose larger or smaller models based on your compute and accuracy needs.
# Comment or uncomment lines to select your active models.
#
# Rule: Enable at most ONE rfdetr model and ONE pet-recognition model
# (one active model per model family).

MODELS_REPOSITORIES = {
    # The model that recognizes where the pet is in the photo
    "rfdetr-nano": "open-noodle/rfdetr-nano",
    # "rfdetr-small": "open-noodle/rfdetr-small",

    # The model that creates the embedding of the pet from a photo
    # "pet-recognition-small": "open-noodle/pet-recognition-small",
    "pet-recognition-base": "open-noodle/pet-recognition-base",
    # "pet-recognition-large": "open-noodle/pet-recognition-large",
}
"""Hugging Face repositories"""

# Minimum confidence threshold for rfdetr detection

RFDETR_CONFIDENCE_THRESHOLD = 0.5
"""Minimum confidence threshold for rfdetr detection"""

# Score formula used to pick which pet to select in a photo when more than one is detected.
# Produces a value in [0, 1] combining the model's confidence that the detection is a pet
# and the normalized area the pet occupies in the image, each scaled by its own weight.
# Both weights must sum to 1 (WEIGHT_CONFIDENCE + WEIGHT_AREA = 1)
# S = C^(WEIGHT_CONFIDENCE) * A^(WEIGHT_AREA)

WEIGHT_CONFIDENCE = 0.7
WEIGHT_AREA = 0.3



############################## NON-CONFIGURABLE VARIABLES ##############################

# Project directories

PROJECT_DIR = Path(__file__).resolve().parent.parent
"""Project directory: where the project is"""
MODELS_DIR = PROJECT_DIR / "models"
"""Project directory: where the model is inside the project"""


# The path of the rfdetr model

MODEL_RFDETR_PATH = (
    MODELS_DIR / "rfdetr-nano" / "detection" / "model.onnx" if "rfdetr-nano" in MODELS_REPOSITORIES
    else MODELS_DIR / "rfdetr-small" / "detection" / "model.onnx" if "rfdetr-small" in MODELS_REPOSITORIES
    else None
)
"""The path of the rfdetr model"""


# The path of the pet-recognition model

MODEL_PET_RECOGNITION_PATH = (
    MODELS_DIR / "pet-recognition-small" / "recognition" / "model.onnx" if "pet-recognition-small" in MODELS_REPOSITORIES
    else MODELS_DIR / "pet-recognition-base" / "recognition" / "model.onnx" if "pet-recognition-base" in MODELS_REPOSITORIES
    else MODELS_DIR / "pet-recognition-large" / "recognition" / "model.onnx" if "pet-recognition-large" in MODELS_REPOSITORIES
    else None
)
"""The path of the pet-recognition model"""


# Which provider should onnxruntime use to execute the models? The default providers are these

DEFAULT_ONNXRUNTIME_PROVIDERS = (
    ["CUDAExecutionProvider", "CPUExecutionProvider"]
    if "CUDAExecutionProvider" in onnxruntime.get_available_providers()
    else ["CPUExecutionProvider"]
)
"""Which provider should onnxruntime use to execute the models? The default providers are these"""


# Model sessions. Ready to use after the models are loaded

rfdetr: onnxruntime.InferenceSession | None = None
"""rfdetr model session. Ready to use after the model is loaded"""
pet_recognition: onnxruntime.InferenceSession | None = None
"""pet-recognition model session. Ready to use after the model is loaded"""


# Image decoding format

DECODE_IMAGE_FORMAT = "RGB"


# ImageNet normalization

MEAN = np.array([0.485, 0.456, 0.406], dtype=np.float32)
STD = np.array([0.229, 0.224, 0.225], dtype=np.float32)


# Types of pets (based on COCO's classes IDs)

CAT_CLASS_ID = 17
DOG_CLASS_ID = 18

# Pet names

CAT_NAME = "CAT"
DOG_NAME = "DOG"
PET_NOT_DETECTED_NAME = "NOT DETECTED"


# rfdetr resize image size value

RFDETR_IMAGE_SIZE = (
    (384, 384) if "rfdetr-nano" in MODELS_REPOSITORIES
    else (512, 512) if "rfdetr-small" in MODELS_REPOSITORIES
    else None
)


# rfdetr resize resampling method

RFDETR_IMAGE_RESAMPLING = Image.Resampling.BILINEAR

# pet-recognition resize resampling method

PET_RECOGNITION_IMAGE_RESAMPLING = Image.Resampling.BICUBIC