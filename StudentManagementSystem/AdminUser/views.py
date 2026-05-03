from django.shortcuts import render,redirect
from professor.models import Professor
from account.models import Account

def Admin(request):
    sysUser = "KRISH"
    sysPass = "1234"
    error = ""
    if request.method == 'POST':
        username = request.POST.get("un")
        password = request.POST.get("password")

        if username == sysUser and password == sysPass :
            return redirect("home")
        else:
            error = "Invalid Username or Password"
            return render(request,"AdminUser/login.html",{"error" : error})

    return render(request,"AdminUser/login.html",{"error" : error})

def home_view(request):
    return render(request,"AdminUser/home.html")

def Add_prof(request):
    if request.method == "POST":
        name = request.POST.get("pn")
        email = request.POST.get("email")
        dept = request.POST.get("dept")
        mobileNo = request.POST.get("mn")

        username = name + email[:4]
        password = name[:4] + email[-4:]
        
        account =  Account.objects.create(
            username = username,
            password=password,
            role = "professor"
        )
        
        Professor.objects.create(
            name = name,
            email = email,
            department = dept,
            mobileNo = mobileNo,
            account = account,
        )

        return redirect("professor")

    return render(request,"AdminUser/prof_add.html")

def Update_prof(request,fk):
    professor = Professor.objects.get(id=fk)
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        dept = request.POST.get("dept")
        mn = request.POST.get("mn")

        professor.name = name
        professor.email = email
        professor.department = dept
        professor.mobileNo = mn
        professor.save()
        return redirect("professor")

    return render(request,"AdminUser/prof_update.html",{'professor' : professor})

def Delete_prof(request,fk):
    professor = Professor.objects.get(id=fk)
    if request.method == "POST":
        professor.delete()
        return redirect("professor")
    return render(request,"AdminUser/prof_delete.html")

def Professor_details(request):
    professor = Professor.objects.all()
    return render(request,"AdminUser/prof_details.html",{'professor' : professor})

def Search_prof(request):
    professor = None
    error = None

    id = request.POST.get("pa")
    if id :
        try :
            professor = Account.objects.get(id=id)
        except Account.DoesNotExist:
            error = "Invalid Account id!!"
    return render(request,"AdminUser/prof_search.html",{'prof' : professor , 'error' : error})