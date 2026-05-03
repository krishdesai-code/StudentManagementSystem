from django.shortcuts import render,redirect
from .models import Student
from account.models import Account
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request,"student/home.html")

def profile_view(request):
    id = request.session.get("id")
    username = request.session.get("username")
    
    if not id :
     return redirect("/")
    
    user = Account.objects.get(id=id,username=username)

    return render(request,"student/profile.html",{'user' : user})

def passwordChange(request):
   error = ""
   id = request.session.get("id")
   account = Account.objects.get(id=id)
   
   if not id :
         return redirect("/")

   if request.method == "POST":
      
      password = request.POST.get("password")
      cpassword = request.POST.get("cpassword")


      if password != cpassword :
         error = "Password does not match with Confirm password!!"
      else :
         account.password = password
         account.save()

         return redirect("profile")
    
   return render(request,"student/Change_pass.html",{'account' : account , 'error' : error})