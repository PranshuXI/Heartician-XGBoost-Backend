from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import os

app = FastAPI()

class HeartInput(BaseModel):
	# Age Sex ChestPainType RestingBP Cholesterol FastingBS RestingECG MaxHR ExerciseAngina Oldpeak ST_Slope
	age: int
	sex: int
	chest_pain_type: int
	resting_bp: int
	cholesterol: int
	fasting_bs: int
	resting_ecg: int
	max_hr: int
	exercise_angina: int
	oldpeak: float
	st_slope: int

# Load model once at startup
model_path = os.path.join("model", "model.pkl")
with open(model_path, "rb") as f:
	model = pickle.load(f)

@app.post("/heartician")
async def predict_heart(input: HeartInput):
	data = [
		input.age,
		input.sex,
		input.chest_pain_type,
		input.resting_bp,
		input.cholesterol,
		input.fasting_bs,
		input.resting_ecg,
		input.max_hr,
		input.exercise_angina,
		input.oldpeak,
		input.st_slope
	]
	prediction = model.predict([data])
	return {"prediction": int(prediction[0])}
