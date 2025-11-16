from django.shortcuts import render

# Create your views here.
def principal(request):
    return render (request,'1-index.html')
def secundaria(request):
    return render (request,'2-index.html')