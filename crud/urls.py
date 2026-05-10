from django.urls import path
from . import views

urlpatterns = [
    path('gender/list', views.gender_list),
    path('gender/add', views.add_gender, name='add_gender'),
    path('gender/edit/<int:gender_id>', views.edit_gender, name='edit_gender'),
    path('gender/delete/<int:gender_id>', views.delete_gender, name='delete_gender')
]

