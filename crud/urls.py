from django.urls import path
from . import views
from django.conf import settings          
from django.conf.urls.static import static

urlpatterns = [
    path('gender/list', views.gender_list),
    path('gender/add', views.add_gender, name='add_gender'),
    path('gender/edit/<int:gender_id>', views.edit_gender, name='edit_gender'),
    path('gender/delete/<int:gender_id>', views.delete_gender, name='delete_gender'),
    path('user/add', views.add_user),
    path('user/list', views.user_list),
    path('user/delete/<int:user_id>', views.delete_user, name='delete_user'),
    path('user/edit/<int:user_id>', views.edit_user, name='edit_user')
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)