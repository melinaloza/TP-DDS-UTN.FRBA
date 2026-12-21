
import json
from itertools import combinations_with_replacement, product
from pathlib import Path

import pet_comparison
import globals
import time


# ---------------------------------------------------------
# Constants
# ---------------------------------------------------------

PET_TYPES = ("Dogs", "Cats")


# ---------------------------------------------------------
# Embedding loading
# ---------------------------------------------------------

def load_embedding(file_path: Path) -> list[float]:
    """Load an embedding from a JSON file."""

    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if isinstance(data, dict):
        if "embedding" not in data:
            raise ValueError(
                f"Missing 'embedding' field in {file_path}"
            )

        data = data["embedding"]

    if not isinstance(data, list) or not data:
        raise ValueError(
            f"Expected a non-empty embedding list in {file_path}"
        )

    if not all(
        isinstance(value, (int, float)) and not isinstance(value, bool)
        for value in data
    ):
        raise ValueError(
            f"Invalid embedding values in {file_path}"
        )

    return data


# ---------------------------------------------------------
# Read all embeddings
# ---------------------------------------------------------

def load_pet_embeddings(
    input_dir: Path,
    pet_type: str,
) -> dict[str, list[tuple[str, list[float]]]]:
    """
    Load all embeddings belonging to each pet.

    Returns:
        {
            "Juan": [
                ("Juan0", [0.1, 0.2, ...]),
                ("Juan1", [0.3, 0.4, ...])
            ],
            "Sol": [...]
        }
    """

    pet_type_dir = input_dir / pet_type

    if not pet_type_dir.is_dir():
        raise FileNotFoundError(
            f"Embeddings directory not found: {pet_type_dir}"
        )

    pets = {}

    for pet_dir in sorted(pet_type_dir.iterdir()):

        if not pet_dir.is_dir():
            continue

        pet_name = pet_dir.name
        embeddings = []

        for embedding_file in sorted(pet_dir.glob("*.json")):

            embedding = load_embedding(embedding_file)

            embeddings.append(
                (embedding_file.stem, embedding)
            )

        if embeddings:
            pets[pet_name] = embeddings

    return pets


# ---------------------------------------------------------
# Compare two pets
# ---------------------------------------------------------


import time


def compare_two_pets(
    pet_a: str,
    embeddings_a: list[tuple[str, list[float]]],
    pet_b: str,
    embeddings_b: list[tuple[str, list[float]]],
) -> dict[str, float]:
    """
    Compare every possible image pair between two pets.
    Print the execution time of each comparison.
    """

    results = {}

    if pet_a == pet_b:
        image_pairs = combinations_with_replacement(
            embeddings_a, 2
        )
    else:
        image_pairs = product(
            embeddings_a, embeddings_b
        )

    for (image_a, embedding_a), (image_b, embedding_b) in image_pairs:

        start_time = time.perf_counter()

        similarity = pet_comparison.compare_embeddings(
            embedding_a,
            embedding_b,
        )

        elapsed_time_ms = (
            time.perf_counter() - start_time
        ) * 1000

        comparison_name = f"{image_a}-{image_b}"

        results[comparison_name] = round(
            float(similarity), 2
        )

        print(
            f"    {comparison_name}: "
            f"{elapsed_time_ms:.4f} ms"
        )

    return results



# ---------------------------------------------------------
# Save comparison results
# ---------------------------------------------------------

def save_comparison(
    output_dir: Path,
    pet_type: str,
    pet_a: str,
    pet_b: str,
    results: dict[str, float],
) -> None:
    """
    Save comparison results as a JSON object.
    """

    comparison_dir = (
        output_dir
        / pet_type
        / f"{pet_a}-{pet_b}"
    )

    comparison_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_file = comparison_dir / f"{pet_a}_{pet_b}.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False,
        )


# ---------------------------------------------------------
# Main test
# ---------------------------------------------------------

def test_compare_embeddings(
    input_dir: Path,
    output_dir: Path,
) -> None:
    """
    Compare all possible embedding pairs for all pets.

    Args:
        input_dir: Directory containing the pet embeddings.
        output_dir: Directory where comparison results will be saved.
    """

    if not input_dir.is_dir():
        raise FileNotFoundError(
            f"Embeddings directory not found: {input_dir}"
        )

    total_pet_pairs = 0
    total_image_comparisons = 0

    for pet_type in PET_TYPES:

        print(f"\nProcessing {pet_type}...")

        pets = load_pet_embeddings(
            input_dir,
            pet_type,
        )

        pet_names = sorted(pets.keys())

        if not pet_names:
            print(f"No embeddings found for {pet_type}.")
            continue

        pet_pairs = combinations_with_replacement(
            pet_names, 2
        )

        for pet_a, pet_b in pet_pairs:

            results = compare_two_pets(
                pet_a,
                pets[pet_a],
                pet_b,
                pets[pet_b],
            )

            save_comparison(
                output_dir,
                pet_type,
                pet_a,
                pet_b,
                results,
            )

            total_pet_pairs += 1
            total_image_comparisons += len(results)

            print(
                f"  {pet_a}-{pet_b}: "
                f"{len(results)} comparisons"
            )

    print("\nComparison test completed.")
    print(f"Pet pairs: {total_pet_pairs}")
    print(f"Image comparisons: {total_image_comparisons}")
    print(f"Results directory: {output_dir}")


# ---------------------------------------------------------
# Entry point
# ---------------------------------------------------------

def main() -> None:

    test_dir = Path(__file__).resolve().parent

    input_dir = globals.PROJECT_DIR / "tests" / "pet-recognition" / "embeddings"
    output_dir = globals.PROJECT_DIR / "tests" / "pet-comparison" / "comparisons"

    test_compare_embeddings(
        input_dir,
        output_dir,
    )


if __name__ == "__main__":
    main()
