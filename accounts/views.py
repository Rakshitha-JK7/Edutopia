from django.shortcuts import render, redirect
from django.contrib.auth import login, logout

from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.core.mail import send_mail
from django.urls import reverse
from .tokens import email_verification_token
from django.contrib.auth import get_user_model
from django.http import HttpResponse
from .models import Partner, Customer

from .forms import CustomUserCreationForm, EmailAuthenticationForm

User = get_user_model()

def send_verification_email(request, user):
    uid = urlsafe_base64_encode(force_bytes(user.pk))
    token = email_verification_token.make_token(user)
    verification_link = request.build_absolute_uri(
        reverse('verify_email', kwargs={'uidb64': uid, 'token': token})
    )
    subject = 'Verify your email'
    message = f'Click the link to verify your account:\n{verification_link}'
    send_mail(
        subject,
        message,
        None, # DEFAULT_FROM_EMAIL
        [user.email],
        fail_silently=False,
    )

def signup_view(request):
    ref_code = request.GET.get('ref', '')
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = True # Active by default for now
            user.save()
            
            # Referral logic
            referral_code = form.cleaned_data.get('referral_code')
            partner = None
            if referral_code:
                try:
                    partner = Partner.objects.get(referral_code=referral_code)
                except Partner.DoesNotExist:
                    pass
            
            Customer.objects.create(
                user=user,
                referred_by=referral_code,
                partner=partner
            )
            
            send_verification_email(request, user)
            return HttpResponse('Please confirm your email address to complete the registration. Check your inbox.')
    else:
        form = CustomUserCreationForm(initial={'referral_code': ref_code})
    return render(request, 'accounts/signup.html', {'form': form})

def verify_email(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and email_verification_token.check_token(user, token):
        user.is_active = True
        user.save()
        return redirect('login')
    else:
        return HttpResponse('Activation link is invalid!')

def login_view(request):
    if request.method == 'POST':
        form = EmailAuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if 'next' in request.POST:
                return redirect(request.POST.get('next'))
            return redirect('home')
    else:
        form = EmailAuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')
    # Handle GET request for logout (optional, or redirect to login)
    logout(request)
    return redirect('login')
