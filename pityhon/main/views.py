from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'main/index.html')

def aboba(request):
    return render(request, 'main/aboba.html')

def contacts(request):
    return render(request, 'main/contacts.html')

def basics(request):
    return render(request, 'main/basics.html')

def sql(request):
    return render(request, 'main/sql.html')
