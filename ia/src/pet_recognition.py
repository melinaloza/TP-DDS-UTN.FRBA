########## Imports

import globals
import load_models
import numpy as np
from PIL import Image, ImageOps
from io import BytesIO



########## Important function

def generate_embedding(images: list[bytes]) -> list[list[float]]:
    validate_all_pet_recognition()

    if not images:
        return []

    # Retrieve ONNX model metadata.
    input_name = get_pet_recognition_input_name()
    output_name = get_pet_recognition_output_name()

    input_height, input_width = get_pet_recognition_resize_definition()

    # Preprocess each image.
    preprocessed_images = []

    for image_bytes in images:
        preprocessed_image = preprocess_image(image_bytes, input_width, input_height)
        preprocessed_images.append(preprocessed_image)

    # Create batch tensor: [N, C, H, W].
    input_tensor = np.ascontiguousarray(
        np.stack(preprocessed_images, axis=0),
        dtype=np.float32
    )

    # Generate embeddings.
    embeddings = globals.pet_recognition.run(
        [output_name],
        {input_name: input_tensor}
    )[0]

    return embeddings.tolist()



########## Support functions

##### Validations

def validate_all_pet_recognition():
    if not load_models.is_pet_recognition_loaded():
        raise RuntimeError("Pet-recognition model has not been loaded.")



##### pet-recognition

def get_pet_recognition_input_name():
    return globals.pet_recognition.get_inputs()[0].name

def get_pet_recognition_output_name():
    return globals.pet_recognition.get_outputs()[0].name

def get_pet_recognition_resize_definition():
    return globals.pet_recognition.get_inputs()[0].shape[2:]

def preprocess_image(image_bytes, resize_width, resize_height):
    with Image.open(BytesIO(image_bytes)) as opened_image:

        image = ImageOps.exif_transpose(opened_image).convert("RGB")

        image = image.resize((resize_width, resize_height), globals.PET_RECOGNITION_IMAGE_RESAMPLING)

        channel_max_value = 255.0
        image_array = np.asarray(image, dtype=np.float32) / channel_max_value

        # Convert HWC to CHW.
        image_array = image_array.transpose(2, 0, 1)

        # Apply ImageNet normalization.
        image_mean = globals.MEAN.reshape(3, 1, 1)
        image_std = globals.STD.reshape(3, 1, 1)
        image_array = (image_array - image_mean) / image_std

    return image_array



