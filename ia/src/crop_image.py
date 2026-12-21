from io import BytesIO
from PIL import Image
from rfdetr import BoundingBox


def crop_image(image_bytes: bytes, bounding_box: BoundingBox) -> bytes:
    image = Image.open(BytesIO(image_bytes))

    cropped_image = image.crop((
        bounding_box.x1,
        bounding_box.y1,
        bounding_box.x2,
        bounding_box.y2
    ))

    output = BytesIO()
    cropped_image.save(output, format=image.format)

    return output.getvalue()


def crop_images(images: list[bytes], bounding_boxes: list[BoundingBox]) -> list[bytes]:
    return [
        crop_image(image, bounding_box)
        for image, bounding_box in zip(images, bounding_boxes)
    ]