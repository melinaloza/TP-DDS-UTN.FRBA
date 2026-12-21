import rfdetr
import globals
import load_models
from pathlib import Path
import time
import crop_image

def test_rfdetr(input_dir: Path, output_dir: Path) -> dict[Path, rfdetr.RfdetrOutput]:

    input_dir = Path(input_dir)
    output_dir = Path(output_dir)

    if not input_dir.is_dir():
        raise FileNotFoundError(f"Image directory not found: {input_dir}")

    # Load models if not loaded
    if not load_models.is_rfdetr_loaded():
        load_models.load_rfdetr()

    # Create the output directory
    output_dir.mkdir(parents=True, exist_ok=True)

    # Replicate the original directory structure
    for directory in input_dir.rglob("*"):
        if directory.is_dir():
            relative_path = directory.relative_to(input_dir)
            (output_dir / relative_path).mkdir(parents=True, exist_ok=True)

    # Find all JPG images recursively
    image_paths = sorted(
        path for path in input_dir.rglob("*")
        if path.is_file() and path.suffix.lower() in (".jpg", ".jpeg")
    )

    results = {}

    for image_path in image_paths:

        # Determine the requested pet species from the directory structure
        relative_path = image_path.relative_to(input_dir)
        pet_directory = relative_path.parts[0]

        if pet_directory == "Dogs":
            pet_type_input = rfdetr.PetTypeInput.DOG

        elif pet_directory == "Cats":
            pet_type_input = rfdetr.PetTypeInput.CAT

        else:
            raise ValueError(
                f"Image must be inside a 'Dogs' or 'Cats' directory: {image_path}"
            )

        # Read the original image as bytes
        image_bytes = image_path.read_bytes()

        # Run RF-DETR detection
        start_time_secs = time.perf_counter()
        detection_results = rfdetr.rfdetr_detect(
            images=[image_bytes],
            pet_type_input=pet_type_input
        )
        end_time_secs = time.perf_counter()
        detection_time_ms = (end_time_secs - start_time_secs) * 1000

        result = detection_results[0]
        results[relative_path] = result

        # Print detection results
        print(f"\nImage: {relative_path}")
        print(f"Pet type: {result.pet_type}")
        print(f"Confidence: {result.confidence}")
        print(f"Detection time: {detection_time_ms:.2f} milliseconds")

        # Skip images without a detected pet
        if result.bounding_box is None:
            print("Bounding box: None")
            print("No crop generated.")
            continue

        print(f"Bounding box: {result.bounding_box}")

        # Determine the corresponding output path
        output_path = output_dir / relative_path
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # Crop the detected pet
        cropped_image_bytes = crop_image.crop_image(
            image_bytes=image_bytes,
            bounding_box=result.bounding_box
        )

        # Save the cropped image
        output_path.write_bytes(cropped_image_bytes)

        print(f"Cropped image saved to: {output_path}")

    print(f"\nProcessed {len(image_paths)} images.")
    print(f"Cropped images directory: {output_dir}")

    return results


# It executes download_models if the file is being executed directly,
# otherwise it'll work as a library when imported and doesn't execute anything by force.
if __name__ == "__main__":
    test_rfdetr(
        input_dir = globals.PROJECT_DIR / "tests" / "images",
        output_dir = globals.PROJECT_DIR / "tests" / "rfdetr" / "images"
    )



