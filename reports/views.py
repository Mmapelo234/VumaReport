from django.shortcuts import render

# Create your views here.
def report_list_view(request):
    return render(request, 'reports/list.html')