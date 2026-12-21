import onnxruntime
import globals


# Loads rfdetr model into memory
def load_rfdetr(providers = globals.DEFAULT_ONNXRUNTIME_PROVIDERS) -> None:
    """Loads rfdetr model into memory"""

    print("Loading 'rfetr' model...")

    onnxruntime.preload_dlls(directory="")
    globals.rfdetr = onnxruntime.InferenceSession(
        globals.MODEL_RFDETR_PATH,
        providers=providers,
    )

    print("'rfdetr' model successfully loaded...")


# Loads pet-recognition model into memory
def load_pet_recognition(providers = globals.DEFAULT_ONNXRUNTIME_PROVIDERS) -> None:
    """Loads pet-recognition model into memory"""
    global pet_recognition

    print("Loading 'pet-recognition' model...")

    onnxruntime.preload_dlls(directory="")
    globals.pet_recognition = onnxruntime.InferenceSession(
        globals.MODEL_PET_RECOGNITION_PATH,
        providers=providers,
    )

    print("'pet-recognition' model successfully loaded...")


# Loads all models
def load_models(providers = globals.DEFAULT_ONNXRUNTIME_PROVIDERS) -> None:
    """Loads all the models"""

    print("Loading all models...")

    load_rfdetr(providers)
    load_pet_recognition(providers)

    print("All models successfully loaded...")



# Unloads rfdetr model from memory
def unload_rfdetr() -> None:
    """Unloads rfdetr model from memory"""

    print("Unloading 'rfetr' model...")

    globals.rfdetr = None

    print("'rfdetr' model successfully unloaded...")


# Unloads pet-recognition model from memory
def unload_pet_recognition() -> None:
    """Unloads pet-recognition model from memory"""

    print("Unloading 'pet-recognition' model...")

    globals.pet_recognition = None

    print("'pet-recognition' model successfully unloaded...")


# Unloads all models
def unload_models() -> None:
    """Unloads all models"""

    print("Unloading all models...")

    unload_pet_recognition()
    unload_rfdetr()

    print("'All models successfully unloaded...")


def is_rfdetr_loaded() -> bool:
    return globals.rfdetr is not None

def is_pet_recognition_loaded() -> bool:
    return globals.pet_recognition is not None

def are_models_loaded() -> bool:
    return is_rfdetr_loaded() and is_pet_recognition_loaded()