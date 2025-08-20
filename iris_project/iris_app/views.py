from django.shortcuts import render
from .ml_model import predict_species

def home(request):
    species = None
    if request.method == "POST":
        try:
            sepal_length = float(request.POST["sepal_length"])
            sepal_width  = float(request.POST["sepal_width"])
            petal_length = float(request.POST["petal_length"])
            petal_width  = float(request.POST["petal_width"])
            species = predict_species([sepal_length, sepal_width, petal_length, petal_width])
        except Exception as e:
            species = f"Error: {e}"
    return render(request, "home.html", {"species": species})
