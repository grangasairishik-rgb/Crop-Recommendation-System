import pickle

from train_model import model


# =====================================================
# SAVE MODEL
# =====================================================

MODEL_FILE = "crop_model.pkl"


with open(MODEL_FILE, "wb") as file:

    pickle.dump(model, file)


print("\n====== Model Saved Successfully ======\n")

print(f"Saved File: {MODEL_FILE}")