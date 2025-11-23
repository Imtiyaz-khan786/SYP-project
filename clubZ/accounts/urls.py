from django.urls import path
from .views import login_page, signup_page, dashboard


urlpatterns = [
    path("login/", login_page, name="login"),
    path("signup/", signup_page, name="signup"),
    path("", login_page, name="home"),
    path("dashboard/", dashboard, name="dashboard"),
]