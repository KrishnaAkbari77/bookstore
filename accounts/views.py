from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from .forms import SignUpForm

def signup(request):
    # 1. Use the sent data, or start empty
    form = SignUpForm(request.POST or None)
    # 2. Save the user and log them in
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("books:home")
    # 3. Show the form
    return render(request, "registration/signup.html", {"form": form})

@login_required
def profile(request):
    print(dict(request.session))
    return render(request, "registration/profile.html")