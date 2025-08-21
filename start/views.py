from django.shortcuts import render


def home(request):
    """View for the home page."""
    return render(request, 'home.html')

# materials/views.py
from django.http import JsonResponse
from .models import Material
from .ai_predictor import predict_properties_from_composition # We will create this file next

def get_material_data(request, material_name):
    """
    API endpoint to get data for a specific material.
    """
    try:
        material = Material.objects.get(name=material_name)
        data = {
            "name": material.name,
            "designation": material.designation,
            "composition": material.composition,
            "mechanical_properties": {
                "yield_strength_mpa": material.yield_strength,
                "uts_mpa": material.uts,
                "elongation_percent": material.elongation,
                "hardness_hb": material.hardness_hb,
            },
            "durability": {
                "fatigue_limit_mpa": material.fatigue_limit,
            },
            "plots": {
                "stress_strain": material.stress_strain_data,
                "sn_curve": material.sn_curve_data,
            }
        }
        return JsonResponse(data)
    except Material.DoesNotExist:
        return JsonResponse({"error": "Material not found"}, status=404)

def predict_material(request):
    """
    API endpoint to predict properties for a new material composition.
    This is where the AI model is called.
    """
    if request.method == 'POST':
        composition = request.POST.get('composition') # Expecting a JSON string
        # Call the AI prediction function
        predicted_data = predict_properties_from_composition(composition)
        return JsonResponse(predicted_data)
    return JsonResponse({"error": "Invalid request method"}, status=400)

def careers(request):
    """View for the careers page."""
    return render(request, 'careers.html')


def thermosolver(request):
    return render(request, 'thermosolver.html')


def stressmaster(request):
    return render(request, 'stress master.html')


def about_us(request):
    """View for the about us page."""
    return render(request, 'about_us.html')


def product(request):
    return render(request, 'product.html')


def mechai(request):
    return render(request,'mech-ai.html')

def fluid_flow(request):
    return render(request,'fluid_flow_ai.html')

def design_master(request):
    return render(request,'design_master.html')

def manufactring_twin(request):
    return render(request,'manufactaring_ai.html')

def robopilot_ai(request):
    return render(request,'robopilot_ai.html')

def mat_si(request):
    return render(request,'mat_si.html')

# Create your views here.
