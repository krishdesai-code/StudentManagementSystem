from django.urls import path
from . import views
urlpatterns = [
    path("",views.Home,name="prof_home"),
    path("students/",views.students_details,name="students"),
    path("students/add",views.student_add,name="student_add"),
    path("students/search",views.student_search,name="student_search"),
    path("student/searchDetails",views.student_deatils_search,name="studentDS"),
    path("student/update/<int:rollno>",views.students_update,name="student_update"),
    path("student/delete/<int:rollno>",views.students_delete,name="student_delete"),
]