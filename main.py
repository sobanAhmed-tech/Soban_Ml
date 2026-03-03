from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import HTMLResponse
import torch
from load_model import load_trained_model
import os
app = FastAPI()

model = load_trained_model()

class InputData(BaseModel):
    feature_0: float
    feature_1: float


# -------------------------
# API Endpoint
# -------------------------
@app.post("/predict")
def predict(data: InputData):
    input_tensor = torch.tensor(
        [[data.feature_0, data.feature_1]],
        dtype=torch.float32
    )

    with torch.no_grad():
        output = model(input_tensor)
        prediction = torch.argmax(output, dim=1).item()

    return {"prediction": prediction}


# -------------------------
# Simple Web UI
# -------------------------
@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>ML Classification App</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #f4f4f4;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
            }
            .container {
                background: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 0 10px rgba(0,0,0,0.1);
                width: 300px;
            }
            input {
                width: 100%;
                padding: 8px;
                margin: 10px 0;
            }
            button {
                width: 100%;
                padding: 10px;
                background: #4CAF50;
                color: white;
                border: none;
                cursor: pointer;
            }
            button:hover {
                background: #45a049;
            }
            h2 {
                text-align: center;
            }
            #result {
                margin-top: 15px;
                font-weight: bold;
                text-align: center;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h2>ML Predictor</h2>
            <input type="number" id="feature0" placeholder="Feature 0" step="any">
            <input type="number" id="feature1" placeholder="Feature 1" step="any">
            <button onclick="predict()">Predict</button>
            <div id="result"></div>
        </div>

        <script>
            async function predict() {
                const feature0 = parseFloat(document.getElementById("feature0").value);
                const feature1 = parseFloat(document.getElementById("feature1").value);

                const response = await fetch("/predict", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        feature_0: feature0,
                        feature_1: feature1
                    })
                });

                const data = await response.json();
                document.getElementById("result").innerText =
                    "Prediction: " + data.prediction;
            }
        </script>
    </body>
    </html>
    """



import os

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 10000))
    uvicorn.run(app, host="0.0.0.0", port=port)