from django import forms
from django.contrib.auth.forms import AuthenticationForm, SetPasswordForm
from .models import User


class StaffLoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Username",
            "autofocus": True,
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Password",
        })
    )


class SiteManagerCreateForm(forms.ModelForm):
    """Used exclusively by a Main Administrator to create Site Manager accounts."""
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Set temporary or initial password (min. 8 characters)",
        }),
        min_length=8,
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Confirm password",
        }),
    )

    class Meta:
        model = User
        fields = ["first_name", "last_name", "username", "email", "phone", "is_active"]
        widgets = {
            "first_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "First name"}),
            "last_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Last name"}),
            "username": forms.TextInput(attrs={"class": "form-control", "placeholder": "Unique username"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "staff@dazingah.example"}),
            "phone": forms.TextInput(attrs={"class": "form-control", "placeholder": "+234 ..."}),
            "is_active": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        if password and confirm_password and password != confirm_password:
            self.add_error("confirm_password", "Passwords do not match.")
        return cleaned_data

    def save(self, commit=True, creator=None):
        user = super().save(commit=False)
        user.role = User.Role.SITE_MANAGER
        user.is_staff = False  # Keeps them out of raw Django Admin
        user.is_superuser = False
        if creator and creator.is_authenticated:
            user.created_by = creator
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user


class SiteManagerPasswordResetForm(SetPasswordForm):
    new_password1 = forms.CharField(
        label="New password",
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
    )
    new_password2 = forms.CharField(
        label="Confirm new password",
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
    )

class SiteManagerUpdateForm(forms.ModelForm):
    """Used by a Main Administrator to edit Site Manager profile details."""
    class Meta:
        model = User
        fields = ["first_name", "last_name", "username", "email", "phone", "is_active"]
        widgets = {
            "first_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "First name"}),
            "last_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Last name"}),
            "username": forms.TextInput(attrs={"class": "form-control", "placeholder": "Unique username"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "staff@dazingah.example"}),
            "phone": forms.TextInput(attrs={"class": "form-control", "placeholder": "+234 ..."}),
            "is_active": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }
