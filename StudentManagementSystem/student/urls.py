from django.urls import path
from . import views
urlpatterns = [
    path("",views.home,name="stu_home"),
    path("profile/",views.profile_view,name="profile"),
    path("profile/changePass/",views.passwordChange,name="pass_change"),
]
