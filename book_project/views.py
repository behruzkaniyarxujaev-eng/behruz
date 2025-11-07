from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def salom_beruvchi(request):
    return HttpResponse("Assalomu alaykum Boy Ota")

def mamlakat(request):
    return HttpResponse("O'zbekiston Respublikasi")

def viloyat(request):
    return HttpResponse("O'zbekiston Respublikasi Surxondaryo viloyati")

def shahar(request):
    return HttpResponse("O'zbekiston Respublikasi Surxondaryo viloyati Termiz shahri")

def akademiya(request):
    return HttpResponse("O'zbekiston Respublikasi Surxondaryo viloyati Termiz shahri Joylinks akademiyasi")