from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Service, Message
from django.contrib import messages

def home(request):
    return render(request, 'traiteur/home.html')

def services(request):
    services_list = Service.objects.all()
    return render(request, 'traiteur/services.html', {'services': services_list})

def galerie(request):
    return render(request, 'traiteur/galerie.html')

def contact(request):
    if request.method == 'POST':
        nom = request.POST['nom']
        email = request.POST['email']
        sujet = request.POST['sujet']
        message_text = request.POST['message']
        Message.objects.create(nom=nom, email=email, sujet=sujet, message=message_text)
        messages.success(request, 'Votre message a été envoyé avec succès!')
        return redirect('contact')
    return render(request, 'traiteur/contact.html')

def test(request):
    return render(request, 'traiteur/test.html')
def capture(request):
    return render(request, 'traiteur/capture.html')

def reservation(request):
    return render(request, 'traiteur/reservation.html')