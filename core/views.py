
from django.shortcuts import get_object_or_404
from .models import Patient, Doctor, Appointment, MedicalRecord
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib import messages

def patient_register(request):
    if request.method == "POST":
        username = request.POST.get("username")



        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
        else:
            User.objects.create_user(
                username=username,

            )
            messages.success(request, "Registration successful!")

    return render(request, "register.html")


def book_appointment(request):
    doctors = Doctor.objects.all()

    if request.method == "POST":
        doctor_id = request.POST['doctor']
        date = request.POST['date']
        time = request.POST['time']

        patient = Patient.objects.get(user=request.user)
        doctor = Doctor.objects.get(id=doctor_id)

        Appointment.objects.create(
            patient=patient,
            doctor=doctor,
            date=date,
            time=time
        )

        messages.success(request, "Appointment Booked Successfully")
        return redirect('patient_dashboard')

    return render(request, 'patient/book_appointment.html', {'doctors': doctors})


def view_medical_records(request):
    patient = Patient.objects.get(user=request.user)
    records = MedicalRecord.objects.filter(patient=patient)

    return render(request, 'patient/medical_records.html', {'records': records})

def view_bills(request):
    patient = Patient.objects.get(user=request.user)
    appointments = Appointment.objects.filter(patient=patient)

    return render(request, 'patient/bills.html', {'appointments': appointments})

from django.shortcuts import render, redirect
from .models import Doctor

def add_doctor(request):
    if request.method == "POST":
        name = request.POST.get("name")
        specialization = request.POST.get("specialization")

        Doctor.objects.create(
            name=name,
            specialization=specialization
        )
        return redirect("dashboard")

    return render(request, "add_doctor.html")


def doctor_appointments(request):
    doctor = Doctor.objects.get(user=request.user)
    appointments = Appointment.objects.filter(doctor=doctor)

    return render(request, 'doctor/appointments.html', {'appointments': appointments})


def add_diagnosis(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    doctor = Doctor.objects.get(user=request.user)

    if request.method == "POST":
        diagnosis = request.POST['diagnosis']
        prescription = request.POST['prescription']

        MedicalRecord.objects.create(
            patient=appointment.patient,
            doctor=doctor,
            diagnosis=diagnosis,
            prescription=prescription
        )

        appointment.status = "Completed"
        appointment.save()

        return redirect('doctor_appointments')

    return render(request, 'doctor/add_diagnosis.html', {'appointment': appointment})

def add_prescription(request, record_id):
    record = get_object_or_404(MedicalRecord, id=record_id)

    if request.method == "POST":
        prescription = request.POST['prescription']
        record.prescription = prescription
        record.save()
        return redirect('doctor_appointments')

    return render(request, 'doctor/add_prescription.html', {'record': record})

def manage_users(request):
    users = User.objects.all()
    return render(request, 'admin_panel/manage_users.html', {'users': users})

def manage_doctors(request):
    doctors = Doctor.objects.all()
    return render(request, 'admin_panel/manage_doctors.html', {'doctors': doctors})



def all_appointments(request):
    appointments = Appointment.objects.all()
    return render(request, 'admin_panel/all_appointments.html', {'appointments': appointments})




def patient_dashboard(request):
    return render(request, 'patient/dashboard.html')

def doctor_dashboard(request):
    return render(request, 'doctor/dashboard.html')

def admin_dashboard(request):
    return render(request, 'admin_panel/dashboard.html')
