import os, json
import numpy as np
from PIL import Image

try:
    from keras.models import load_model
    USE_TF = True
except Exception:
    USE_TF = False

HERE = os.path.dirname(__file__)
ROOT = os.path.dirname(HERE)
MODEL_PATH = os.path.join(ROOT, "models", "distracted_model.hdf5")
LABELS_JSON = os.path.join(ROOT, "assets", "class_name_map.json")

with open(LABELS_JSON, "r") as f:
    HUMAN_LABELS = json.load(f)

IDX_TO_CODE = {i: f"c{i}" for i in range(10)}

model = None
if USE_TF and os.path.exists(MODEL_PATH):
    model = load_model(MODEL_PATH)

def _prepare_tensor(pil_img):
    img = pil_img.convert("RGB").resize((128, 128))
    x = np.asarray(img).astype("float32")/255.0 - 0.5
    return np.expand_dims(x, axis=0)

def return_prediction(pil_img):
    if model is None:
        return HUMAN_LABELS["c0"]  # SAFE_DRIVING fallback

    tensor = _prepare_tensor(pil_img)
    y = model.predict(tensor, verbose=0)
    idx = int(np.argmax(y, axis=1))
    code = IDX_TO_CODE.get(idx, "c0")
    return HUMAN_LABELS.get(code, "SAFE_DRIVING")
