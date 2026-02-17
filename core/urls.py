from django.urls import path
from . import views

urlpatterns = [

    # DASHBOARDS
    # =========================
    path('patient/dashboard/', views.patient_dashboard),
    path('doctor/dashboard/', views.doctor_dashboard),
    path("add-doctor/", views.add_doctor, name="add_doctor"),
    path('admin_panel/dashboard/', views.admin_dashboard),

    # =========================
    # PATIENT MODULE
    # =========================
    path('', views.patient_register ),
    path('patient/book-appointment/', views.book_appointment, name='book_appointment'),
    path('patient/medical-records/', views.view_medical_records, name='medical_records'),
    path('patient/bills/', views.view_bills, name='view_bills'),

    # =========================
    # DOCTOR MODULE
    # =========================
    path('doctor/appointments/', views.doctor_appointments, name='doctor_appointments'),
    path('doctor/add-diagnosis/<int:appointment_id>/', views.add_diagnosis, name='add_diagnosis'),
    path('doctor/add-prescription/<int:record_id>/', views.add_prescription, name='add_prescription'),

    # =========================
    # ADMIN MODULE
    # =========================
    path('admin_panel/manage-users/', views.manage_users, name='manage_users'),
    path('admin_panel/manage-doctors/', views.manage_doctors, name='manage_doctors'),
    path('admin_panel/all-appointments/', views.all_appointments, name='all_appointments'),
]
