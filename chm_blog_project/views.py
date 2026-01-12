from django.shortcuts import redirect,render
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.contrib import messages
from django.conf import settings
from .forms import ContactForm

def about(request):
    return render(request,'about.html')

@login_required
def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']

            user = request.user

            full_message = f"""
New Contact Message Received

Username: {user.username}

Message:
{message}
            """

            send_mail(
                subject,
                full_message,
                settings.DEFAULT_FROM_EMAIL,
                ['karanmijhar171@gmail.com'],
                fail_silently=False,
            )

            messages.success(request, "Your message has been sent successfully!")
            return redirect('contact')

    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})
