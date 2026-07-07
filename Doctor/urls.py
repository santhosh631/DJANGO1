from django.urls import path
from . import views

urlpatterns = [
    # Template URLs
    path('', views.doctor_home, name='doctor_home'),
    path('details/', views.doctor_details, name='doctor_details'),
    path('profile/', views.doctor_profile, name='doctor_profile'),
    path('contact/', views.doctor_contact, name='doctor_contact'),
    
    # API URLs
    path('api/', views.doctor_api_home, name='doctor_api_home'),
    path('api/details/', views.doctor_api_details, name='doctor_api_details'),
    path('api/add/', views.doctor_api_add, name='doctor_api_add'),
    path('api/update/', views.doctor_api_update, name='doctor_api_update'),
    path('api/delete/', views.doctor_api_delete, name='doctor_api_delete'),
    
    # Dynamic URLs
    path('<int:doctor_id>/', views.doctor_id_view, name='doctor_id_view'),
    path('<str:doctor_name>/', views.doctor_name_view, name='doctor_name_view'),
]
