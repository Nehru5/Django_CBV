"""
URL configuration for cbv project.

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
from userapp.views import UserCreateView,UserListView,UserDetailView,UserUpdateView,UserDeleteView,RetreiveUpdateDelete

urlpatterns = [
    path('admin/', admin.site.urls),
    path("api/createuser/",UserCreateView.as_view()),
    path("api/users/",UserListView.as_view()),
    path("api/userdetail/<int:pk>/",UserDetailView.as_view()),
    path("api/userupdate/<int:pk>/",UserUpdateView.as_view()),
    path("api/userdelete/<int:pk>/",UserDeleteView.as_view()),
    path("api/mixins/<int:pk>/",RetreiveUpdateDelete.as_view())
]
