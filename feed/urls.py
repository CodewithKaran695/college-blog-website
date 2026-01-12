
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views

from . import views

app_name = 'feed'

urlpatterns = [
    path('',views.feed_page,name='feed_page'),
    path('create_post',views.create_post,name='create_post'),
    path('post/<int:id>/edit/',views.edit_post,name='edit_post'),
    path('post/<int:id>/delete',views.delete_post,name='delete_post'),
    path('post/<int:id>/', views.post_detail, name='post_detail'),
    
    path('like/<int:post_id>/', views.toggle_like, name='toggle_like'),
    path('my_posts',views.my_posts,name='my_posts')



]

