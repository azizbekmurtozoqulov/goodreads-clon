from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect
from django.views import View


from users.forms import UserCreateForm


class RegisterView(View):
    def get(self, request):
        form = UserCreateForm()
        return render(request, "users/register.html", {
            "form": form
        })

    def post(self, request):
        form = UserCreateForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("users:login")

        # form xatolari shu yerda qoladi
        return render(request, "users/register.html", {
            "form": form
        })


class LoginView(View):
    def get(self, request):
        form = AuthenticationForm(request)
        return render(request, "users/login.html", {
            "form": form
        })

    def post(self, request):
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            messages.success(request, "You have logged in successfully.")

            return redirect("books:list")



        return render(request, "users/login.html", {
            "form": form
        })


class ProfileView(LoginRequiredMixin, View): # LoginRequiredMixin deb o'zgartirildi
    def get(self, request):
        return render(request, "users/profile.html", {"user": request.user})


class LogoutView(LoginRequiredMixin, View):
    def get(self, request):
        logout(request)
        messages.info(request, "You have successfully logged out.")
        return redirect("landing_page")

