from django.urls import path
from .viewes.signup import Signup
from .viewes.login import Login,logout
from .viewes.homepage import HomePage
from . import views

urlpatterns=[
    path('',HomePage.as_view(),name='homepage'),
    path('signup',Signup.as_view(),name='signup'),
    path('login',Login.as_view(),name='login'),
    path('logout', logout, name='logout'),
    
]