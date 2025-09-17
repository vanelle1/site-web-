from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
     path('home/', views.home, name='home'), 
    path('services/', views.services, name='services'),
    path('galerie/', views.galerie, name='galerie'),
    path('contact/', views.contact, name='contact'),
    path('test/', views.test, name='test'),
    path('capture/',views.capture,name='capture'),
     path('reservation/',views.reservation,name='reservation')
]

