from django.shortcuts import render,redirect
from .models import Messages

def message_show(request):
    role = request.session.get("role")

    if role == 'student':
       message = Messages.objects.all()
       return render(request,'messages/s_message.html',{'message' : message})
    
    elif role == 'professor':
     message = Messages.objects.all()
     return render(request,'messages/detail.html',{'message' : message})
    
    else:
       return redirect("/")

def add_new(request):
    role = request.session.get('role')
    if request.method == 'POST':
           name = request.session.get('username')
           message = request.POST.get('m')

           if name == None :
            return redirect("/")
           elif role == 'student':
            return redirect("messages_home")
           else :
              message = Messages.objects.create(
                 prof_name = name,
                 message_detail = message
              )
              return redirect("messages_home")

    return render(request,"messages/add_message.html")