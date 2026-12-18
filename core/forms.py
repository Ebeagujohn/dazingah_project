from django import forms
from .models import Enquiry


class EnquiryForm(forms.ModelForm):
    # Honeypot field to catch basic automated spam (FR-75)
    website_url = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            "class": "d-none",
            "tabindex": "-1",
            "autocomplete": "off",
        }),
    )

    class Meta:
        model = Enquiry
        fields = ["full_name", "email", "phone", "company", "subject", "message"]
        widgets = {
            "full_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Your full name",
                "required": True,
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "you@example.com",
                "required": True,
            }),
            "phone": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "+234 ...",
            }),
            "company": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Organization or company name (optional)",
            }),
            "subject": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Subject of your enquiry",
                "required": True,
            }),
            "message": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 5,
                "placeholder": "How can Dazingah Icons Concepts Limited assist you?",
                "required": True,
            }),
        }

    def clean_website_url(self):
        honeypot = self.cleaned_data.get("website_url", "").strip()
        if honeypot:
            raise forms.ValidationError("Spam submission detected.")
        return honeypot

    def clean_full_name(self):
        name = self.cleaned_data.get("full_name", "").strip()
        if len(name) < 2:
            raise forms.ValidationError("Please enter your full name.")
        return name

    def clean_subject(self):
        subject = self.cleaned_data.get("subject", "").strip()
        if len(subject) < 3:
            raise forms.ValidationError("Please provide a brief subject.")
        return subject

    def clean_message(self):
        message = self.cleaned_data.get("message", "").strip()
        if len(message) < 10:
            raise forms.ValidationError("Please enter a more detailed message (at least 10 characters).")
        return message