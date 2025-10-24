import joblib
import os
from pathlib import Path


MODEL_DIR = Path(__file__).resolve().parent / ".." / ".." / "models"
MODEL_DIR = MODEL_DIR.resolve()


VEC_PATH = MODEL_DIR / "vec.joblib"
CLF_PATH = MODEL_DIR / "intent_clf.joblib"


# lazy load
_vec = None
_clf = None




def load_models():
    global _vec, _clf
    if _vec is None or _clf is None:
        if not VEC_PATH.exists() or not CLF_PATH.exists():
            raise FileNotFoundError("Model artifacts not found. Run the training script first.")
        _vec = joblib.load(VEC_PATH)
        _clf = joblib.load(CLF_PATH)
        return _vec, _clf




def predict_intent(text: str):
    vec, clf = load_models()
    x = vec.transform([text])
    proba = clf.predict_proba(x)[0]
    intent = clf.classes_[proba.argmax()]
    confidence = float(proba.max())
    return {"intent": intent, "confidence": confidence}