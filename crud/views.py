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
    
from .models import Genders

def add_user(request):
    genders = Genders.objects.all()

    if request.method == 'POST':
        # your save logic here
        pass

    return render(request, 'user/AddUser.html', {'genders': genders})

# ... existing imports ...
from .models import Genders, Users 

def user_list(request):
    # Fetch all users from the database
    users = Users.objects.select_related('gender')
    
    # Pass the users to the template via the context dictionary
    return render(request, 'user/UsersList.html', {'users': users})

    
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from .models import Genders, Users # Ensure your User model is imported

def add_user(request):
    genders = Genders.objects.all()

    if request.method == 'POST':
        # 1. Collect data from AddUser.html input 'name' attributes
        full_name = request.POST.get('full_name')
        gender_id = request.POST.get('gender')
        birth_date = request.POST.get('birth_date')
        address = request.POST.get('address')
        contact_number = request.POST.get('contact_number')
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        # 2. Basic Validation (Optional but recommended)
        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return render(request, 'user/AddUser.html', {'genders': genders})

        try:
            # 3. Save to Database
            gender_instance = Genders.objects.get(gender_id=gender_id)
            
            Users.objects.create(
                full_name=full_name,
                gender=gender_instance,
                birth_date=birth_date,
                address=address,
                contact_number=contact_number,
                email=email,
                username=username,
                password=make_password(password) # Always hash passwords
            )

            # 4. Trigger the Alert
            messages.success(request, 'User added successfully!')
            
            # 5. Redirect to the list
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
            new_name = request.POST.get('full_name') 
            user_data.full_name = new_name 
            user_data.save()
            messages.success(request, 'User updated successfully!')
            return redirect('/user/list')
        
        except Exception as e:
            return HttpResponse(f'Error occurred during update: {e}')
    
    return render(request, 'user/EditUser.html', {'user': user_data})