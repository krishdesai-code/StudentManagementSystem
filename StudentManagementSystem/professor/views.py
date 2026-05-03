from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from student.models import Student
from account.models import Account



def Home(request):
    return render(request,"professor/home.html")

def student_add(request):
    if request.method == "POST":
     
     name = request.POST.get("name")
     gender = request.POST.get("gender")
     email = request.POST.get("email")
     mobile_no = request.POST.get("mn")
     dob = request.POST.get("dob")
     std = request.POST.get("std")
     stream = request.POST.get("stream")
     medium = request.POST.get("medium")

     password = name[:4].lower() + mobile_no[-4:]
     account = Account.objects.create(
            username = name,
            password = password,
            role = 'student'
        )

     Student.objects.create(
            name=name,
            gender=gender,
            email=email,
            dob=dob,
            mobile_no=mobile_no,
            std=std,
            stream=stream,
            medium=medium,
            account=account
        )

     return redirect("students")

    return render(request,"professor/add_student.html")

def students_details(request):
    student = Student.objects.all()
    return render(request,"professor/student_details.html",{"student" : student})

def students_update(request,rollno):
    student = Student.objects.get(rollno=rollno)

    if request.method == "POST" :
        student.name = request.POST.get("name")
        student.email = request.POST.get("email")
        student.gender = request.POST.get("gender")
        student.std = request.POST.get("std")
        student.stream = request.POST.get("stream")
        student.medium = request.POST.get("medium")
        student.mobile_no = request.POST.get("mn")
        student.dob = request.POST.get("dob")
        student.save()
        return redirect("students")
    return render(request,"professor/student_update.html",{'student' : student})

def students_delete(request,rollno):
    student = get_object_or_404(Student,rollno=rollno)

    if request.method == "POST":
        student.delete()
        return redirect("students")
    return render(request,"professor/delete_student.html",{'student' : student})

def student_search(request):
    account = None
    error = None
    if request.method == "POST":
        id = request.POST.get("rn")

        try :
            account = Account.objects.get(id=id,role='student')
        except Account.DoesNotExist:
            error = "Invalid Account Id!!!"

    return render(request,"professor/search_student.html",{'account' : account , 'error' : error })

def student_deatils_search(request):
    if request.method == "POST":
        query = request.POST.get("ss")
        student = Student.objects.none()
        if query:
         student = Student.objects.filter(name__icontains=query)  
         context = {
             'students' : student,
             'query' : query
         }
    return render(request,"professor/student_details.html",context)