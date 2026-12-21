from pydantic import BaseModel
from pet_type import PetTypeOutput



class PetIdentity(BaseModel):
    embedding: list[float] | None
    pet_type_detected: PetTypeOutput
    confidence: float