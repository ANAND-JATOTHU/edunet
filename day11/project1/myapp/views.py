from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def home(request):
    # return HttpResponse("Welcome to the Home Page!")
    return render(request, 'index.html') 

def about(request):
    # return HttpResponse("This is the About Page!")
    return render(request, 'about.html')
# # ADD THIS PART:
# def about(request):
#     return HttpResponse("This is the About Page!")
def contact(request):
#     return HttpResponse("This is the Contact Page!")
    return render(request, 'contact.html')

def services(request):
    return HttpResponse("This is the Services Page!")   