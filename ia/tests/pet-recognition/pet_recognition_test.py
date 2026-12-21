
########## Imports

import json
import math
import time
from pathlib import Path

import globals
from pet_recognition import generate_embedding
import load_models


########## Constants

EMBEDDING_DIMENSIONS = 512

NORMALIZATION_TOLERANCE = 1e-3

PET_TYPES = ("Dogs", "Cats")

IMAGE_EXTENSIONS = {".jpg", ".jpeg"}


########## Functions


def validate_embedding(embedding: list[float], image_path: Path) -> None:
    """
    Validate the dimensions, values and L2 normalization of an embedding.
    """

    # Validate the embedding dimensions.
    if len(embedding) != EMBEDDING_DIMENSIONS:
        raise ValueError(
            f"Invalid embedding dimensions for {image_path}.\n"
            f"Expected: {EMBEDDING_DIMENSIONS}\n"
            f"Received: {len(embedding)}"
        )

    # Validate that every value is finite.
    if not all(math.isfinite(value) for value in embedding):
        raise ValueError(
            f"Embedding contains NaN or infinite values: {image_path}"
        )

    # Calculate the L2 norm.
    norm = math.sqrt(
        math.fsum(value * value for value in embedding)
    )

    # Validate L2 normalization.
    if not math.isclose(
        norm,
        1.0,
        rel_tol=NORMALIZATION_TOLERANCE,
        abs_tol=NORMALIZATION_TOLERANCE
    ):
        raise ValueError(
            f"Embedding is not L2-normalized: {image_path}\n"
            f"Expected norm: 1.0\n"
            f"Received norm: {norm}"
        )


def save_embedding(embedding: list[float], output_path: Path) -> None:
    """
    Save an embedding as a JSON file.
    """

    # Create the parent directories if they don't exist.
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Write to a temporary file first.
    temporary_path = output_path.with_suffix(".json.tmp")

    with temporary_path.open("w", encoding="utf-8") as file:
        json.dump(
            embedding,
            file,
            indent=4,
            allow_nan=False
        )

    # Replace the destination file after a successful write.
    temporary_path.replace(output_path)


def run_generate_embedding_test(
    input_dir: Path,
    output_dir: Path
) -> int:
    """
    Generate and save an embedding for every cropped pet image.

    Input:
        input_dir: Directory containing the cropped pet images.
        output_dir: Directory where the JSON embeddings are saved.

    Output:
        Total number of successfully generated embeddings.
    """

    ########## Initial validation

    # Load models if not loaded
    if not load_models.is_pet_recognition_loaded():
        load_models.load_pet_recognition()

    # Ensure that the input directory exists.
    if not input_dir.is_dir():
        raise FileNotFoundError(
            f"Input directory does not exist: {input_dir}"
        )

    # Ensure that both pet-type directories exist.
    for pet_type in PET_TYPES:
        pet_type_dir = input_dir / pet_type

        if not pet_type_dir.is_dir():
            raise FileNotFoundError(
                f"Pet-type directory does not exist: {pet_type_dir}"
            )

    ########## Process dogs and cats

    total_embeddings = 0

    for pet_type in PET_TYPES:

        print(f"\n{'=' * 50}")
        print(f"Processing {pet_type}")
        print(f"{'=' * 50}")

        pet_type_input_dir = input_dir / pet_type

        # Get the directories of all named pets.
        pet_directories = sorted(
            path
            for path in pet_type_input_dir.iterdir()
            if path.is_dir()
        )

        if not pet_directories:
            raise RuntimeError(
                f"No named pet directories found in: {pet_type_input_dir}"
            )

        ########## Process each named pet

        for pet_directory in pet_directories:

            pet_name = pet_directory.name

            print(f"\nProcessing pet: {pet_name}")

            # Get all JPG/JPEG images belonging to this pet.
            image_paths = sorted(
                path
                for path in pet_directory.iterdir()
                if path.is_file()
                and path.suffix.lower() in IMAGE_EXTENSIONS
            )

            if not image_paths:
                print(f"WARNING: No images found for {pet_name}. Skipping.")
                continue

            # Prevent different images from overwriting the same JSON file.
            image_stems = [path.stem for path in image_paths]

            if len(image_stems) != len(set(image_stems)):
                raise RuntimeError(
                    f"Duplicate image filenames (ignoring extensions) "
                    f"found for {pet_name}."
                )

            print(f"Found {len(image_paths)} images.")

            # Create the corresponding output directory.
            pet_output_dir = output_dir / pet_type / pet_name

            pet_output_dir.mkdir(parents=True, exist_ok=True)

            ########## Process images individually

            for image_path in image_paths:

                # Read the image as bytes.
                image = image_path.read_bytes()

                # Measure the embedding generation time.
                start_time = time.perf_counter()

                embeddings = generate_embedding([image])

                elapsed_time = (
                    time.perf_counter() - start_time
                ) * 1000

                # Ensure exactly one embedding was generated.
                if len(embeddings) != 1:
                    raise RuntimeError(
                        f"Expected 1 embedding for {image_path}, "
                        f"but received {len(embeddings)}."
                    )

                embedding = embeddings[0]

                # Convert embedding values to standard Python floats.
                embedding = [float(value) for value in embedding]

                # Validate the generated embedding.
                validate_embedding(embedding, image_path)

                # Preserve the original image filename.
                output_path = pet_output_dir / f"{image_path.stem}.json"

                # Save the embedding.
                save_embedding(embedding, output_path)

                total_embeddings += 1

                print(
                    f"Saved: {output_path} "
                    f"| Generation time: {elapsed_time:.2f} ms"
                )

            print(
                f"Completed {pet_name}: {len(image_paths)} embeddings."
            )

    ########## Final summary

    print(f"\n{'=' * 50}")
    print("EMBEDDING GENERATION COMPLETED")
    print(f"{'=' * 50}")
    print(f"Total embeddings generated: {total_embeddings}")
    print(f"Output directory: {output_dir}")

    return total_embeddings


########## Main

if __name__ == "__main__":

    run_generate_embedding_test(
        input_dir=Path(globals.PROJECT_DIR) / "tests" / "rfdetr" / "images",
        output_dir=Path(globals.PROJECT_DIR) / "tests" / "pet-recognition" / "embeddings"
    )
