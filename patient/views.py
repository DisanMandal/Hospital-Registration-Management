from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Patient
from .forms import PatientForm


def home(request):
    total_patients = Patient.objects.count()
    return render(request, 'home.html', {'total_patients': total_patients})


def about(request):
    return render(request, 'about.html')


def register_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Patient registered successfully!')
            return redirect('register')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PatientForm()
    return render(request, 'register.html', {'form': form})


def patient_list(request):
    query = request.GET.get('q', '').strip()
    patients = Patient.objects.all()

    if query:
        patients = patients.filter(
            Q(name__icontains=query) |
            Q(doctor__icontains=query) |
            Q(disease__icontains=query) |
            Q(phone__icontains=query)
        )

    paginator = Paginator(patients, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'patient_list.html', {
        'page_obj': page_obj,
        'query': query,
    })


def update_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            messages.success(request, 'Patient record updated successfully!')
            return redirect('patient_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PatientForm(instance=patient)
    return render(request, 'update.html', {'form': form, 'patient': patient})


def delete_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        patient.delete()
        messages.success(request, 'Patient record deleted successfully!')
        return redirect('patient_list')
    return render(request, 'delete.html', {'patient': patient})
