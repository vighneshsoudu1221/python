from django.shortcuts import render
from django.http import HttpResponse

def display(request):
    return HttpResponse("hello ")

def register(request):
    if request.method == "GET":
        return render(request, "firstapp/registration.html")

    name = request.POST.get("name", "").strip()
    email = request.POST.get("email", "").strip()

    if not name or not email:
        return render(
            request,
            "firstapp/registration.html",
            {"result": "Please enter both name and email."},
        )

    return render(
        request,
        "firstapp/registration.html",
        {"result": f"Registered {name} with email {email}"},
    )


# Create your views here.
