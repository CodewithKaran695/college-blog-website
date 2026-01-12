from django.shortcuts import render,redirect
from .forms import SignUpForm
# Create your views here.
from django.contrib.auth import authenticate, login, logout
def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request,user)
            return redirect('profiles:edit_profile')


    else:
        form = SignUpForm()
    return render(request,'signup.html',{'form':form})