from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

# Template Views
def patient_home(request):
    return render(request, 'patient.html')

def patient_details(request):
    return render(request, 'patient_details.html')

def patient_report(request):
    return render(request, 'patient_report.html')

def patient_bill(request):
    return render(request, 'patient_bill.html')

# API Views
@require_http_methods(["GET"])
def patient_api_home(request):
    return JsonResponse({"message": "Welcome to Patient API"})

@require_http_methods(["GET"])
def patient_api_details(request):
    return JsonResponse({
        "patient_id": "P201",
        "patient_name": "Rahul Sharma",
        "age": 28,
        "gender": "Male",
        "disease": "Viral Fever"
    })

@csrf_exempt
@require_http_methods(["POST"])
def patient_api_add(request):
    return JsonResponse({"message": "Patient Added Successfully"})

@csrf_exempt
@require_http_methods(["PUT"])
def patient_api_update(request):
    return JsonResponse({"message": "Patient Updated Successfully"})

@csrf_exempt
@require_http_methods(["DELETE"])
def patient_api_delete(request):
    return JsonResponse({"message": "Patient Deleted Successfully"})

# Dynamic URL Views
def patient_id_view(request, patient_id):
    return HttpResponse(f"Patient ID : {patient_id}")

def patient_name_view(request, patient_name):
    return HttpResponse(f"Patient Name : {patient_name}")
