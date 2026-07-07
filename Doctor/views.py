from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

# Template Views
def doctor_home(request):
    return render(request, 'doctor.html')

def doctor_details(request):
    return render(request, 'doctor_details.html')

def doctor_profile(request):
    return render(request, 'doctor_profile.html')

def doctor_contact(request):
    return render(request, 'doctor_contact.html')

# API Views
@require_http_methods(["GET"])
def doctor_api_home(request):
    return JsonResponse({"message": "Welcome to Doctor API"})

@require_http_methods(["GET"])
def doctor_api_details(request):
    return JsonResponse({
        "doctor_id": "D101",
        "doctor_name": "Dr. Ramesh Kumar",
        "specialization": "Cardiologist",
        "experience": "12 Years",
        "hospital": "City Hospital"
    })

@csrf_exempt
@require_http_methods(["POST"])
def doctor_api_add(request):
    return JsonResponse({"message": "Doctor Added Successfully"})

@csrf_exempt
@require_http_methods(["PUT"])
def doctor_api_update(request):
    return JsonResponse({"message": "Doctor Updated Successfully"})

@csrf_exempt
@require_http_methods(["DELETE"])
def doctor_api_delete(request):
    return JsonResponse({"message": "Doctor Deleted Successfully"})

# Dynamic URL Views
def doctor_id_view(request, doctor_id):
    return HttpResponse(f"Doctor ID : {doctor_id}")

def doctor_name_view(request, doctor_name):
    return HttpResponse(f"Doctor Name : {doctor_name}")
