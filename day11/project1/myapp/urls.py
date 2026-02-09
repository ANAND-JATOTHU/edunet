from django.urls import path
from . import views
urlpatterns = [
    # path('',include('myapp.urls')),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('services/', views.services, name='services'),
    path('index/', views.home, name='index'),
]
