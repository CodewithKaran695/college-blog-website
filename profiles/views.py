from django.shortcuts import render,redirect
from .forms import Profile_edit_form
from django.contrib.auth.decorators import login_required
# Create your views here.
@login_required

@login_required
def my_profile(request):
    profile = request.user.profile

    context = {
        'profile':profile
    }

    return render(request,'profile_view.html',context)


@login_required
def edit_profile(request):
    profile = request.user.profile

    if request.method == "POST":
        form = Profile_edit_form(request.POST,request.FILES,instance=profile)
        if form.is_valid():
            form.save()
            return redirect('feed:feed_page')

    else:
        form = Profile_edit_form(instance=profile)
    return render(request,'edit_profile.html',{'form':form})