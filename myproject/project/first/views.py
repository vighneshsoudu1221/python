from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def display(request):
    return HttpResponse("hello from javascript")

def show(request):
    return HttpResponse("we are good students")

def sendhtmlresponse(request):
    http_resp = render(request, "first.html")
    return http_resp
