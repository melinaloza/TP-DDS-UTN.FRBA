from pydantic import BaseModel
from pet_type import PetTypeInput
from fastapi import UploadFile, File, Form

class Pet:
    def __init__(
        self,
        images: list[UploadFile] = File(...),
        pet_type: PetTypeInput = Form(...)
    ):
        self.images = images
        self.pet_type = pet_type