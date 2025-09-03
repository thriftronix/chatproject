"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from app.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('signup/', SignupApi.as_view(), name='Signup' ),
    path('login/', LoginApi.as_view(), name= 'Login' ),
    path('logout/', Logout.as_view(), name= 'Logout'),
    path('checklogin/', Checklogin.as_view(), name = 'Check Login'),
    path('getalluser/', Getalluser.as_view(), name = 'GetAllUser'),
    path('createprivateroom', Creteprivateroom.as_view(), name='Create Private Room')
]
