from django.urls import path
from . import views

urlpatterns = [
    path("",views.message_show,name='messages_home'),
    path("add/",views.add_new,name='messages_add'),
]
