from django.urls import path
from . import views

urlpatterns = [
    path("",views.Admin,name="login_admin"),
    path("home/",views.home_view,name="home"),
    path("professor/",views.Professor_details,name="professor"),
    path("professor/add",views.Add_prof,name="prof_add"),
    path("professor/update/<int:fk>/",views.Update_prof,name="prof_update"),
    path("professor/delete/<int:fk>/",views.Delete_prof,name="prof_delete"),
    path("professor/search",views.Search_prof,name="prof_search")
    
]
