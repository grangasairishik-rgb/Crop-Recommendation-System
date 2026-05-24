import pickle
import numpy as np


# =====================================================
# LOAD TRAINED MODEL
# =====================================================

MODEL_PATH = "crop_model.pkl"


def load_model():

    with open(MODEL_PATH, "rb") as file:
        model = pickle.load(file)

    return model


# =====================================================
# GENERATE REASON FUNCTION
# =====================================================

def generate_reason(crop, N, P, K, temperature, humidity, ph, rainfall):

    reasons = []

    # Rainfall Analysis
    if rainfall > 150:
        reasons.append(
            "high rainfall supports crop growth"
        )

    elif rainfall < 50:
        reasons.append(
            "low rainfall is suitable for dry farming crops"
        )

    # Humidity Analysis
    if humidity > 70:
        reasons.append(
            "high humidity creates favorable conditions"
        )

    elif humidity < 40:
        reasons.append(
            "low humidity supports drought-resistant crops"
        )

    # Temperature Analysis
    if 20 <= temperature <= 30:
        reasons.append(
            "temperature is ideal for cultivation"
        )

    elif temperature > 35:
        reasons.append(
            "high temperature favors heat-tolerant crops"
        )

    # pH Analysis
    if 6 <= ph <= 7.5:
        reasons.append(
            "soil pH is well balanced"
        )

    elif ph < 5:
        reasons.append(
            "acidic soil conditions influence crop suitability"
        )

    # Nutrient Analysis
    if N > 80:
        reasons.append(
            "high nitrogen improves plant growth"
        )

    if P > 40:
        reasons.append(
            "sufficient phosphorus supports root development"
        )

    if K > 40:
        reasons.append(
            "potassium improves crop resistance and quality"
        )

    # Final Reason
    if reasons:

        final_reason = (
            f"{crop.title()} is recommended because "
            + ", ".join(reasons)
            + "."
        )

    else:

        final_reason = (
            f"{crop.title()} is suitable based on the given soil conditions."
        )

    return final_reason


# =====================================================
# PREDICT TOP 3 CROPS
# =====================================================

def predict_top_3(input_data, model):

    input_array = np.array(input_data).reshape(1, -1)

    probabilities = model.predict_proba(input_array)[0]

    classes = model.classes_

    top_3_indices = np.argsort(probabilities)[-3:][::-1]

    results = []

    # Extract Input Values
    N, P, K, temperature, humidity, ph, rainfall = input_data

    for idx in top_3_indices:

        crop_name = classes[idx]

        confidence = round(probabilities[idx] * 100, 2)

        reason = generate_reason(
            crop_name,
            N,
            P,
            K,
            temperature,
            humidity,
            ph,
            rainfall
        )

        results.append({
            "crop": crop_name,
            "confidence_percent": confidence,
            "reason": reason
        })

    return results