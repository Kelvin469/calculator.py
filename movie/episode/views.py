from django.shortcuts import render

# Create your views here.

def indexd(request):
    return render(request, 'index.html')
def short(request):
    return render(request, 'short.html')

def about(request):
    return render(request, 'about.html')