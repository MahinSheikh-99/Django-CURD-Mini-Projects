"""
URL configuration for demoproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from demoproject import views

#for Image
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Home
    path('home/', views.home_page),

    # Signup
    path('signup/', views.signup_page),
    path('signup_submit/', views.signup_submit),

    # Login
    path('login/', views.login_page, name='login_page'),
    path('login_submit/', views.login_submit),

    # My Profile
    path('my_profile/<str:userid>', views.my_profile),
    path('update_profile/', views.update_profile),

    # Show Data
    path('showall/', views.showall),
    path('showall/<str:userid>', views.show_profile), #show_profile_data

    # Search Data
    path('search_page/', views.search_page),
    path('search_data/', views.search_data),

    # Delete Data
    path('delete_data/<str:userid>', views.delete_data),
]

# For Image
if settings.DEBUG:
    urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)

