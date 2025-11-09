from django.shortcuts import render
from .forms import CalorieForm
import os
import pickle
import numpy as np
from django.conf import settings

# -------------------------------
# Load Model (only once)
# -------------------------------
model_path = os.path.join(settings.BASE_DIR, "calories_model.pkl")

with open(model_path, "rb") as f:
    model = pickle.load(f)

# -------------------------------
# Prediction View
# -------------------------------
def predict_calories(request):
    prediction = None

    if request.method == "POST":
        form = CalorieForm(request.POST)
        if form.is_valid():
            age = form.cleaned_data["age"]
            gender = 0 if form.cleaned_data["gender"] == "male" else 1
            weight = form.cleaned_data["weight"]
            height = form.cleaned_data["height"]
            activity = form.cleaned_data["activity"]

            input_data = np.array([[age, gender, weight, height, activity]])
            prediction = model.predict(input_data)[0]
    else:
        form = CalorieForm()

    return render(
        request,
        "predictor/index.html",
        {"form": form, "prediction": prediction}
    )
