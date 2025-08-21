# materials/ai_predictor.py
import json
import random


def predict_properties_from_composition(composition_str: str):
    """
    Placeholder AI Predictor.
    In a real application, this function would load a pre-trained model
    (e.g., a neural network or gradient boosting model) to predict properties.
    """
    composition = json.loads(composition_str)
    carbon_content = composition.get("C", 0)

    # Simple rule-based prediction (replace with real ML model)
    yield_strength = 250 + 400 * carbon_content + random.uniform(-10, 10)
    uts = 400 + 300 * carbon_content + random.uniform(-20, 20)
    elongation = 30 - 25 * carbon_content + random.uniform(-2, 2)

    # Generate dummy stress-strain data based on predictions
    strain_points = [i * 0.01 for i in range(int(elongation))]
    stress_points = [min(uts, s * (yield_strength / 0.002)) for s in strain_points]

    return {
        "predicted_properties": {
            "yield_strength_mpa": round(yield_strength),
            "uts_mpa": round(uts),
            "elongation_percent": round(elongation, 1),
        },
        "plots": {
            "stress_strain": {
                "strain": strain_points,
                "stress": stress_points
            }
        }
    }