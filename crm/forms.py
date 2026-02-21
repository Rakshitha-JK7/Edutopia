from django import forms
from django.contrib.auth import get_user_model
from accounts.models import Partner

User = get_user_model()

class PartnerCreationForm(forms.ModelForm):
    username = forms.CharField(max_length=150, required=True)
    email = forms.EmailField(required=True)
    full_name = forms.CharField(max_length=255, required=True)
    phone = forms.CharField(max_length=20, required=False)
    password = forms.CharField(widget=forms.PasswordInput, required=True)
    
    class Meta:
        model = Partner
        fields = ('referral_code', 'company_name')

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("A user with this email already exists.")
        return email

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("This username is already taken.")
        return username

    def save(self, commit=True):
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            email=self.cleaned_data['email'],
            password=self.cleaned_data['password'],
            full_name=self.cleaned_data['full_name'],
            phone=self.cleaned_data['phone'],
            role='partner',
            is_active=True # Admin created partners are active by default
        )
        partner = super().save(commit=False)
        partner.user = user
        if commit:
            partner.save()
        return partner
