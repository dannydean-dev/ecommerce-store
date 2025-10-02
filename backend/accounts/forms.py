from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
import re

from .models import Address, User


class UserEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            "avatar", "first_name", "last_name", "phone", "bio", 
            "date_of_birth", "gender", "newsletter_subscription", "sms_notifications"
        ]
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'bio': forms.Textarea(attrs={'rows': 3}),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if phone:
            # Remove all non-digit characters except +
            phone = re.sub(r'[^\d+]', '', phone)
            if not re.match(r'^\+?1?\d{9,15}$', phone):
                raise ValidationError("Enter a valid phone number.")
        return phone


class UserAvatarForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["avatar"]

    def clean_avatar(self):
        avatar = self.cleaned_data.get('avatar')
        if avatar:
            # Check file size (5MB limit)
            if avatar.size > 5 * 1024 * 1024:
                raise ValidationError("Image file too large. Size should not exceed 5MB.")
            
            # Check file type
            allowed_types = ['image/jpeg', 'image/png', 'image/gif', 'image/webp']
            if avatar.content_type not in allowed_types:
                raise ValidationError("Unsupported file type. Please upload a JPEG, PNG, GIF, or WebP image.")
        
        return avatar


class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    phone = forms.CharField(
        max_length=20,
        validators=[RegexValidator(r'^\+?1?\d{9,15}$', message="Enter a valid phone number.")],
        help_text="Enter your phone number"
    )
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    terms_accepted = forms.BooleanField(
        required=True,
        widget=forms.CheckboxInput(),
        label="I agree to the Terms of Service and Privacy Policy"
    )

    class Meta:
        model = User
        fields = [
            "username", "email", "first_name", "last_name", "phone", 
            "password1", "password2", "terms_accepted"
        ]

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError("A user with this email already exists.")
        return email

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if User.objects.filter(phone=phone).exists():
            raise ValidationError("A user with this phone number already exists.")
        return phone

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.phone = self.cleaned_data['phone']
        if commit:
            user.save()
        return user


class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = [
            'address_type', 'is_default', 'first_name', 'last_name', 'company',
            'phone', 'address_line_1', 'address_line_2', 'city', 'state_province',
            'postal_code', 'country', 'instructions'
        ]
        widgets = {
            'address_line_1': forms.TextInput(attrs={'placeholder': 'Street address, P.O. box, company name, c/o'}),
            'address_line_2': forms.TextInput(attrs={'placeholder': 'Apartment, suite, unit, building, floor, etc.'}),
            'instructions': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Delivery instructions (optional)'}),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if phone:
            phone = re.sub(r'[^\d+]', '', phone)
            if not re.match(r'^\+?1?\d{9,15}$', phone):
                raise ValidationError("Enter a valid phone number.")
        return phone

    def clean_postal_code(self):
        postal_code = self.cleaned_data.get('postal_code')
        if postal_code:
            # Basic validation for postal codes
            if not re.match(r'^[A-Za-z0-9\s-]{3,10}$', postal_code):
                raise ValidationError("Enter a valid postal code.")
        return postal_code


class AddressEditForm(AddressForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make address_type read-only for editing
        self.fields['address_type'].widget.attrs['readonly'] = True
        self.fields['address_type'].widget.attrs['disabled'] = True
