from django.shortcuts import render

def news_home(request):
    data = {
        "title": "News Page1",
        "values": [True, 100, "500", "Header"],
        "carObj": {
            "name": "Audi",
            "model": "Q7",
            "year": 2000,
            "price": 50000,
            "autoTransmition": True,

        }
    }
    return render(request,'news/news_home.html', data)

# Create your views here.
