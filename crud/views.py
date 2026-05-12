from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from .models import Genders
from django.core.paginator import Paginator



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
    
from .models import Genders


from django.core.paginator import Paginator
from django.db.models import Q

def user_list(request):

    query = request.GET.get('search', '')

    if query:
        users = Users.objects.select_related('gender').filter(
            Q(full_name__icontains=query) |
            Q(username__icontains=query) |
            Q(email__icontains=query)
        )
    else:
        users = Users.objects.select_related('gender').all()

    paginator = Paginator(users, 15)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    return render(request, 'user/UsersList.html', {
        'users': page_obj,
        'page_obj': page_obj,
        'query': query
    })
    
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from .models import Genders, Users

def add_user(request):
    genders = Genders.objects.all()

    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        gender_id = request.POST.get('gender')
        birth_date = request.POST.get('birth_date')
        address = request.POST.get('address')
        contact_number = request.POST.get('contact_number')
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        profile_pic = request.FILES.get('profile_picture')

        if not contact_number.isdigit():
            messages.error(request, 'Contact number must contain numbers only.')
            return render(request, 'user/AddUser.html', {'genders': genders})

        if Users.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
            return render(request, 'user/AddUser.html', {'genders': genders})
        
        if len(password) < 8:
            messages.error(request, 'Password must be at least 8 characters.')
            return render(request, 'user/AddUser.html', {'genders': genders})

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return render(request, 'user/AddUser.html', {'genders': genders})

        try:
            gender_instance = Genders.objects.get(gender_id=gender_id)
            
            Users.objects.create(
                full_name=full_name,
                gender=gender_instance,
                birth_date=birth_date,
                address=address,
                contact_number=contact_number,
                email=email,
                username=username,
                password=make_password(password),
                profile_picture=profile_pic
            )

            messages.success(request, 'User added successfully!')
            
            return redirect('/user/list')

        except Exception as e:
            messages.error(request, f'Error: {e}')

    return render(request, 'user/AddUser.html', {'genders': genders})



from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import HttpResponse
from .models import Users

def delete_user(request, user_id):
    try:
        user_data = get_object_or_404(Users, user_id=user_id)

        if request.method == 'POST':
            user_data.delete()

            messages.success(request, 'User deleted successfully.')
            return redirect('/user/list')

        return render(request, 'user/DeleteUser.html', {'user': user_data})

    except Exception as e:
        return HttpResponse(f'Error occurred during deletion: {e}')
    
from django.shortcuts import render, get_object_or_404

def edit_user(request, user_id):
    user_data = get_object_or_404(Users, user_id=user_id)
    
    if request.method == 'POST':
        try:
            user_data.full_name = request.POST.get('full_name')

            profile_pic = request.FILES.get('profile_picture')

            if profile_pic:
                user_data.profile_picture = profile_pic

            user_data.save()

            messages.success(request, 'User updated successfully!')
            return redirect('/user/list')

        except Exception as e:
            return HttpResponse(f'Error occurred during update: {e}')

    return render(request, 'user/EditUser.html', {'user': user_data})

