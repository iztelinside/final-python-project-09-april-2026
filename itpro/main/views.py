
from django.shortcuts import render
# from django.http import HttpResponse

def index(request):
    # return HttpResponse('<h2>Hello Main Page</h2>')
    data = {
        "title": "Main Page1",
        "values": [True, 100, "500", "Header"],
        "carObj": {
            "name": "Audi",
            "model": "Q7",
            "year": 2000,
            "price": 50000,
            "autoTransmition": True,

        }
    }
    return render(request, 'main/index.html', data)

def about(request):
    # return HttpResponse('<h2>Hello About Page</h2>')
    return render(request, 'main/about.html', {"about" : "About Page1"})
