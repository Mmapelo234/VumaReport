from django.shortcuts import render
from django.http import HttpResponse  # ✅ Add this import

def home_view(request):
    print("✅ home_view was called!")  # ✅ Add this debug line
    return render(request, 'pages/home.html')