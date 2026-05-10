from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from .models import Genders

def gender_list(request):
    try:
        genders = Genders.objects.all()
        return render(request, 'gender/GenderList.html', {'genders': genders})
    except Exception as e:
        return HttpResponse(f'Error occured during load genders: {e}')


def add_gender(request):
    try:
        if request.method == 'POST':
            gender = request.POST.get('gender')

            Genders.objects.create(gender=gender)

            messages.success(request, 'Gender added successfully!')
            return redirect('/gender/list')  # FIXED (important)

        else:
            return render(request, 'gender/AddGender.html')

    except Exception as e:
        return HttpResponse(f'Error occured during add gender: {e}')
    
from django.shortcuts import render, get_object_or_404

def edit_gender(request, gender_id):
    gender_data = get_object_or_404(Genders, gender_id=gender_id)
    
    if request.method == 'POST':
        try:
            new_name = request.POST.get('gender')
            gender_data.gender = new_name
            gender_data.save()
            
            messages.success(request, 'Gender updated successfully!')
            return redirect('/gender/list')
        except Exception as e:
            return HttpResponse(f'Error occurred during update: {e}')
    
    return render(request, 'gender/EditGender.html', {'gender': gender_data})

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import HttpResponse
from .models import Genders

def delete_gender(request, gender_id):
    try:
        gender_data = get_object_or_404(Genders, gender_id=gender_id)

        if request.method == 'POST':
            gender_data.delete()

            messages.success(request, 'Gender deleted successfully.')
            return redirect('/gender/list')

        return render(request, 'gender/DeleteGender.html', {'gender': gender_data})

    except Exception as e:
        return HttpResponse(f'Error occurred during deletion: {e}')