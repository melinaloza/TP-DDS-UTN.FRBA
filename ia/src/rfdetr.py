# Input: set of images (usually in .jpg format, but it may work with other formats)
# Output: type of the pet (dog, cat or not_detected), and the location of the pet in the photo (the dimensions)


########## Imports

import globals
import numpy as np
import onnxruntime
from PIL import Image, ImageOps
from io import BytesIO
from dataclasses import dataclass
import load_models
from pet_type import *



########## Structures

@dataclass
class BoundingBox:
    x1: int
    y1: int
    x2: int
    y2: int
    width: int
    height: int

@dataclass
class RfdetrOutput:
    pet_type: PetTypeOutput
    confidence: float
    bounding_box: BoundingBox | None



########## Important function

# Input: a list of images in jpg format (it should work on other formats, but it's not tested) and the pet's type in the images.
# Output: a list of detections, the pet type detected, the confidence and the bounding box where the pet is
def rfdetr_detect(images: list[bytes], pet_type_input: PetTypeInput) -> list[RfdetrOutput]:

    validate_all_rfdetr()

    target_class_id = pet_type_input_to_class_id(pet_type_input)
    model_input_name = get_rfdetr_input_name()

    results = []

    # Iterate images
    for image_bytes in images:
        image = convert_to_rgb_format(image_bytes)
        original_width, original_height = image.size
        resized_image = image.resize(globals.RFDETR_IMAGE_SIZE, globals.RFDETR_IMAGE_RESAMPLING)
        input_tensor = get_rfdetr_input_tensor(resized_image)

        boxes, raw_logits = globals.rfdetr.run(
            ["dets", "labels"], # "dets" request returns the predicted bounding boxes; "labels" request returns the raw class logits for each prediction.
            {model_input_name: input_tensor}
        )

        probabilities = sigmoid(raw_logits)
        target_class_scores = probabilities[0, :, target_class_id]
        valid_indices = np.where(is_valid_score(target_class_scores))[0]

        best_detection = None
        best_score = -1.0

        for index in valid_indices:
            cx, cy, width, height = boxes[0, index]

            x1, y1, x2, y2 = cxcywh_to_xyxy(cx, cy, width, height)
            x1, x2 = coordinate_to_image_pixel(
                denormalize([x1, x2], original_width),
                0,
                original_width
            )
            y1, y2 = coordinate_to_image_pixel(
                denormalize([y1, y2], original_height),
                0,
                original_height
            )

            if x2 <= x1 or y2 <= y1:
                continue

            original_image_area = original_width * original_height
            area = area_rectangle(x2 - x1, y2 - y1)
            area_ratio = ratio(area, original_image_area)
            confidence = float(target_class_scores[index])

            score = calculate_score(confidence, area_ratio)

            if score > best_score:
                best_score = score

                best_detection = RfdetrOutput(
                    pet_type=pet_type_input_to_pet_type_output(pet_type_input),
                    confidence=confidence,
                    bounding_box=BoundingBox(
                        x1=x1,
                        y1=y1,
                        x2=x2,
                        y2=y2,
                        width=x2 - x1,
                        height=y2 - y1
                    )
                )

        if best_detection is None:
            pet_confidence = float(np.max(target_class_scores))
            not_detected_confidence = 1.0 - pet_confidence
            best_detection = RfdetrOutput(
                pet_type = PetTypeOutput.NOT_DETECTED,
                confidence = not_detected_confidence,
                bounding_box = None
            )

        results.append(best_detection)

    return results





########## Support functions

##### Validations

def validate_all_rfdetr():
    if not load_models.is_rfdetr_loaded():
        raise RuntimeError("RF-DETR model has not been loaded.")



##### rfdetr

def get_rfdetr_input_name() -> str:
    return globals.rfdetr.get_inputs()[0].name

# The image must be in format "RGB"
def get_rfdetr_input_tensor(resized_image: Image.Image):
    """ The image must be in format "RGB" """
    channel_max_value = 255.0
    image_array = np.asarray(resized_image, dtype=np.float32) / channel_max_value # Convert to NumPy array and scale to [0, 1]
    image_array = (image_array - globals.MEAN) / globals.STD # Normalize RGB channels
    image_array = np.transpose(image_array, (2, 0, 1)) # Change layout from HWC to CHW
    input_tensor = np.expand_dims(image_array, axis=0) # Add batch dimension
    return input_tensor

def calculate_score(confidence, area_ratio):
    return confidence ** globals.WEIGHT_CONFIDENCE * area_ratio ** globals.WEIGHT_AREA

def is_valid_score(score):
    return score >= globals.RFDETR_CONFIDENCE_THRESHOLD



##### Image processing

def convert_to_rgb_format(image_bytes: bytes) -> Image.Image:
    with Image.open(BytesIO(image_bytes)) as image:
        image_out = ImageOps.exif_transpose(image).convert("RGB")
    return image_out

# CXCYWH -> XYXY
def cxcywh_to_xyxy(cx, cy, width, height):
    mid_width = width / 2
    mid_height = height / 2
    return [
        cx - mid_width,
        cy - mid_height,
        cx + mid_width,
        cy + mid_height,
    ]

# Normalized coordinates -> pixel coordinates
def denormalize(coordinates, original_magnitude):
    return [coordinate * original_magnitude for coordinate in coordinates]

# Clip coordinates to image boundaries and round to nearest integer
def coordinate_to_image_pixel(coordinates, min_value, max_value):
    return [
        round(np.clip(coordinate, min_value, max_value))
        for coordinate in coordinates
    ]



##### Miscellaneous

def area_rectangle(width, height):
    return width * height

# Return the ratio of a to b (a / b)
def ratio(a, b):
    return a / b

def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))




