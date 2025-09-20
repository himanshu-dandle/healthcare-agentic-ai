from fastapi import APIRouter

router = APIRouter()

# Mock healthcare data
mock_data = {
    "covid": {
        "symptoms": ["Fever", "Cough", "Tiredness", "Loss of taste/smell"],
        "prevention": ["Wear mask", "Wash hands", "Maintain distance"]
    },
    "diabetes": {
        "symptoms": ["Increased thirst", "Frequent urination", "Fatigue"],
        "prevention": ["Healthy diet", "Exercise", "Regular check-ups"]
    }
}

@router.get("/health-info/{condition}")
def get_health_info(condition: str):
    """Return healthcare info for a given condition"""
    info = mock_data.get(condition.lower())
    if info:
        return {"condition": condition, "info": info}
    return {"error": "Condition not found"}
