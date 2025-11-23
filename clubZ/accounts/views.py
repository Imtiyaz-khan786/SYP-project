from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from .forms import LoginForm, SignupForm
from django.contrib import messages

def dashboard(request):
    return render(request, "dashboard.html")

# LOGIN VIEW
def login_page(request):
    form = LoginForm()

    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(username=username, password=password)

            if user is not None:
                login(request, user)
                return redirect("dashboard")  # redirect after login
            else:
                return render(request, "login.html", {
                    "form": form,
                    "error": "Invalid username or password"
                })

    return render(request, "login.html", {"form": form})


# SIGNUP VIEW
def signup_page(request):
    if request.method == "POST":
        fullName = request.POST.get("fullName")
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm = request.POST.get("confirm")

        # ----------- VALIDATION ----------------
        if password != confirm:
            return render(request, "signup.html", {
                "error": "Passwords do not match!"
            })

        if User.objects.filter(username=username).exists():
            return render(request, "signup.html", {
                "error": "Username already taken!"
            })

        if User.objects.filter(email=email).exists():
            return render(request, "signup.html", {
                "error": "Email already registered!"
            })

        # ---------- CREATE USER -----------------
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.first_name = fullName
        user.save()

        messages.success(request, "Account created successfully! Please log in.")
        return redirect("login")

    return render(request, "signup.html")
