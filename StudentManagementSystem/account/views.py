from django.shortcuts import render,redirect
from .models import Account

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("un")
        password = request.POST.get("password")

        try:
            account = Account.objects.get(
                username=username,
                password=password
            )

            request.session['id'] = account.pk
            request.session['username'] = account.username
            request.session['role'] = account.role

            if account.role == "professor":
                return redirect("/professor")
            else:
                return redirect("/student")

        except Account.DoesNotExist:
            error = "Invalid Username or Password!!"
            return render(request, "account/login.html", {'error': error})

    return render(request, "account/login.html")

def logout_view(request):
    request.session.flush()
    return redirect("login")