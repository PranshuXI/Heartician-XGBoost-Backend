# ❤️ Heartician API

Welcome to the **Heartician Backend** – the wildest, fastest, and most heart-thumping prediction API in the game! 🚀

## What is this?

This is not your grandma's API. This is a FastAPI-powered, machine-learning-fueled, heart-health prediction engine. Plug in your numbers, and let the Heartician tell you what your ticker is thinking!

## How to Use

1. **Start the server:**
	 ```bash
	 uvicorn main:app --reload
	 ```

2. **POST your heart data to `/heartician`**
	 - Endpoint: `POST /heartician`
	 - Content-Type: `application/json`
	 - Example payload:
		 ```json
		 {
            "age": 63,
            "sex": 1,
            "cp": 0,
            "trestbps": 140,
            "chol": 195,
            "fbs": 0,
            "restecg": 0,
            "thalach": 179,
            "exang": 0,
            "oldpeak": 0.0,
            "slope": 0,
            "ca": 0,
            "thal": 0
        }
		 ```

3. **Get your prediction:**
	 - Response:
		 ```json
		 { "prediction": 1 }
		 ```
	 - What does it mean? Only the Heartician knows... (But usually, 1 means risk, 0 means safe!)

## Why Heartician?

- ⚡ **Blazing Fast**: Powered by FastAPI, so you get answers before your heart skips a beat.
- 🤖 **Machine Learning Magic**: Uses a trained model to predict heart disease risk.
- 🦸 **Super Simple**: Just send a POST request. No drama, no fuss.
- 😎 **Cool Factor**: Because boring APIs are so last decade.

## Model Details

The model is loaded from `model/model.pkl`. It expects 13 features:

- age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal

## Feature Encoding

Some features use numeric encoding. Here’s how to convert your categorical values:

- **ChestPainType**
	- 'ATA': 0
	- 'NAP': 1
	- 'ASY': 2
	- 'TA' : 3
- **RestingECG**
	- 'Normal': 0
	- 'ST'    : 1
	- 'LVH'   : 2
- **ST_Slope**
	- 'Up'  : 0
	- 'Flat': 1
	- 'Down': 2
- **ExerciseAngina**
	- 'N' : 0
	- 'Y' : 1
- **Sex**
	- 'M' : 0
	- 'F' : 1

Make sure to use these codes when sending your data. Heartician loves numbers!

## Wanna Test?

Try it out with [Swagger UI](http://localhost:8000/docs) once the server is running. It's interactive, it's shiny, it's Heartician!

## Disclaimer

This API is for educational and entertainment purposes. Don't bet your life on it. Consult a real doctor for real advice!

---

Made with ❤️ by Heartician. Keep your heart happy!
