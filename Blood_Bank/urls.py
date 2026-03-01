"""Blood_Bank URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from blood_app.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', Home, name='home'),
    path('admin_home', admin_home, name='admin_home'),
    path('about', About, name='about'),
    path('contact', Contact, name='contact'),
    path('gallery', Gallery, name='gallery'),
    path('login/', Login_User, name='login'),
    path('profile', profile, name='profile'),
    path('admin_login', admin_login, name='admin_login'),
    path('register', Signup_User, name='register'),
    # path('signin', Signup_User, name='signin'),
    path('logout/', Logout, name='logout'),
    path('change_password', Change_Password, name='change_password'),
    path('view_user', view_user, name='view_user'),
    path('edit_profile/<int:pid>', edit_profile, name='edit_profile'),
    path('add_category', add_category, name='add_category'),
    path('view_category', view_category, name='view_category'),
    path('delete_category/<int:pid>', delete_category, name='delete_category'),
    path('edit_category/<int:pid>', edit_category, name='edit_category'),
    path('search_blood', search_blood, name='search_blood'),
    path('donate_blood', donate_blood, name='donate_blood'),
    path('request_blood', request_blood, name='request_blood'),
    path('donator_blood', donator_blood, name='donator_blood'),
    # Removed history, order, and payment endpoints as requested
    path('delete_user/<int:pid>', delete_user, name='delete_user'),
    path('doctor_chat', doctor_chat, name='doctor_chat'),
]+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
