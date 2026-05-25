from django.http import HttpResponse 
from django.shortcuts import render

def homePage(request):
    return render(request,"templates/index.html")

def aboutUs(request):
    return HttpResponse("Welcome To about us page")

def course(request,id):
    return HttpResponse(f"welcome that is {id}")