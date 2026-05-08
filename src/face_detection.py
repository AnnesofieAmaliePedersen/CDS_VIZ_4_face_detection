# imports
from facenet_pytorch import MTCNN
from PIL import Image, ImageFile

# fix for corrupted images
ImageFile.LOAD_TRUNCATED_IMAGES = True

# initialize model
mtcnn = MTCNN(keep_all=True)

# count faces
def count_faces(image_path):
    try:
        # load image
        img = Image.open(image_path).convert("RGB")

        # resize for speed
        img.thumbnail((800, 800))

        # detect faces
        boxes, _ = mtcnn.detect(img)

        # no faces detected
        if boxes is None:
            return 0

        return len(boxes)

    except Exception as e:
        print(f"ERROR: Skipping image: {image_path}")
        return 0