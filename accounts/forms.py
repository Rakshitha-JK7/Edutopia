from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from .models import Partner

User = get_user_model()

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    full_name = forms.CharField(max_length=255, required=True)
    phone = forms.CharField(max_length=20, required=False)
    referral_code = forms.CharField(max_length=50, required=False, help_text="Optional referral code")

    class Meta:
        model = User
        fields = ("username", "email", "full_name", "phone")

    def clean_referral_code(self):
        code = self.cleaned_data.get('referral_code')
        if code:
            if not Partner.objects.filter(referral_code=code).exists():
                raise forms.ValidationError("Invalid referral code.")
        return code

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        user.full_name = self.cleaned_data["full_name"]
        user.phone = self.cleaned_data["phone"]
        user.role = 'customer' # Default to customer
        if commit:
            user.save()
        return user

from django.contrib.auth.forms import AuthenticationForm

class EmailAuthenticationForm(AuthenticationForm):
    username = forms.EmailField(widget=forms.EmailInput(attrs={'autofocus': True}), label="Email Address")

