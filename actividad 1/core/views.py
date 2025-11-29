from django.http import HttpResponse
from django.shortcuts import render

def pruebas(request):
    return HttpResponse("hoasla pruebas")

def template_pruebas(request):
    return render(request, 'core/index.html')
