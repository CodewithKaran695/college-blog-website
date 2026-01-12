
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views

from . import views

app_name = 'profiles'

urlpatterns = [
        path('',views.my_profile,name='my_profile'),
        path('edit_profile',views.edit_profile,name='edit_profile'),

]

