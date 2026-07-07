from django.urls import path
from . import views

urlpatterns = [
    # Template URLs
    path('', views.patient_home, name='patient_home'),
    path('details/', views.patient_details, name='patient_details'),
    path('report/', views.patient_report, name='patient_report'),
    path('bill/', views.patient_bill, name='patient_bill'),
    
    # API URLs
    path('api/', views.patient_api_home, name='patient_api_home'),
    path('api/details/', views.patient_api_details, name='patient_api_details'),
    path('api/add/', views.patient_api_add, name='patient_api_add'),
    path('api/update/', views.patient_api_update, name='patient_api_update'),
    path('api/delete/', views.patient_api_delete, name='patient_api_delete'),
    
    # Dynamic URLs
    path('<int:patient_id>/', views.patient_id_view, name='patient_id_view'),
    path('<str:patient_name>/', views.patient_name_view, name='patient_name_view'),
]
