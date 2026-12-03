from django.shortcuts import render

def time_view(request):
    return render(request, 'time.html')