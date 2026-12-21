from enum import Enum
import globals


class PetTypeInput(Enum):
    DOG = "DOG"
    CAT = "CAT"

class PetTypeOutput(Enum):
    DOG = "DOG"
    CAT = "CAT"
    NOT_DETECTED = "NOT_DETECTED"


def pet_type_input_to_class_id(pet_type: PetTypeInput):
    if pet_type == PetTypeInput.DOG:
        return globals.DOG_CLASS_ID
    elif pet_type == PetTypeInput.CAT:
        return globals.CAT_CLASS_ID
    raise ValueError("pet_type must be PetTypeInput.DOG or PetTypeInput.CAT.")

def pet_type_input_to_pet_type_output(pet_type: PetTypeInput) -> PetTypeOutput:
    if pet_type == PetTypeInput.DOG:
        return PetTypeOutput.DOG
    elif pet_type == PetTypeInput.CAT:
        return PetTypeOutput.CAT
    raise ValueError("pet_type must be PetTypeInput.DOG or PetTypeInput.CAT.")