from django import forms
from core.models import SiteSettings
from portfolio.models import LeadershipMember, Partner, Project, Sector, Service


class SiteSettingsForm(forms.ModelForm):
    class Meta:
        model = SiteSettings
        fields = [
            "company_name",
            "cac_number",
            "email",
            "phone",
            "secondary_phone",
            "office_address",
            "business_hours",
            "map_embed_url",
            "hero_headline",
            "hero_subheadline",
            "hero_cta_text",
            "about_profile",
            "vision",
            "mission",
            "core_values",
            "show_leadership_page",
            "show_partners_page",
        ]
        widgets = {
            "company_name": forms.TextInput(attrs={"class": "form-control"}),
            "cac_number": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "phone": forms.TextInput(attrs={"class": "form-control"}),
            "secondary_phone": forms.TextInput(attrs={"class": "form-control"}),
            "office_address": forms.Textarea(attrs={"class": "form-control", "rows": 2}),
            "business_hours": forms.TextInput(attrs={"class": "form-control"}),
            "map_embed_url": forms.URLInput(attrs={"class": "form-control"}),
            "hero_headline": forms.TextInput(attrs={"class": "form-control"}),
            "hero_subheadline": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "hero_cta_text": forms.TextInput(attrs={"class": "form-control"}),
            "about_profile": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "vision": forms.Textarea(attrs={"class": "form-control", "rows": 2}),
            "mission": forms.Textarea(attrs={"class": "form-control", "rows": 2}),
            "core_values": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "show_leadership_page": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "show_partners_page": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }


class SectorForm(forms.ModelForm):
    class Meta:
        model = Sector
        fields = [
            "name",
            "summary",
            "detailed_activities",
            "image",
            "image_alt",
            "display_order",
            "is_published",
        ]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "summary": forms.Textarea(attrs={"class": "form-control", "rows": 2}),
            "detailed_activities": forms.Textarea(attrs={"class": "form-control", "rows": 5}),
            "image": forms.ClearableFileInput(attrs={"class": "form-control"}),
            "image_alt": forms.TextInput(attrs={"class": "form-control"}),
            "display_order": forms.NumberInput(attrs={"class": "form-control", "min": 0}),
            "is_published": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = [
            "title",
            "sector",
            "summary",
            "description",
            "image",
            "image_alt",
            "has_detail_page",
            "is_featured",
            "is_published",
        ]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "sector": forms.Select(attrs={"class": "form-select"}),
            "summary": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "image": forms.ClearableFileInput(attrs={"class": "form-control"}),
            "image_alt": forms.TextInput(attrs={"class": "form-control"}),
            "has_detail_page": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "is_featured": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "is_published": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            "title",
            "sector",
            "status",
            "location",
            "summary",
            "description",
            "image",
            "image_alt",
            "is_verified",
            "is_featured",
            "is_published",
        ]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "sector": forms.Select(attrs={"class": "form-select"}),
            "status": forms.Select(attrs={"class": "form-select"}),
            "location": forms.TextInput(attrs={"class": "form-control"}),
            "summary": forms.Textarea(attrs={"class": "form-control", "rows": 2}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "image": forms.ClearableFileInput(attrs={"class": "form-control"}),
            "image_alt": forms.TextInput(attrs={"class": "form-control"}),
            "is_verified": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "is_featured": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "is_published": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }

class LeadershipMemberForm(forms.ModelForm):
    class Meta:
        model = LeadershipMember
        fields = [
            "full_name",
            "role_title",
            "short_summary",
            "bio",
            "focus_areas",
            "leadership_philosophy",
            "photo",
            "photo_alt",
            "display_order",
            "is_published",
        ]
        widgets = {
            "full_name": forms.TextInput(attrs={"placeholder": "e.g. Amb. Professor Ishaku Yakubu Daji"}),
            "role_title": forms.TextInput(attrs={"placeholder": "e.g. Director, Project Management & Operations"}),
            "short_summary": forms.Textarea(
                attrs={"rows": 3, "placeholder": "Short 2–3 sentence summary shown on the main Leadership card"}
            ),
            "bio": forms.Textarea(
                attrs={"rows": 8, "placeholder": "Full executive biography (separate paragraphs with a blank line)"}
            ),
            "focus_areas": forms.Textarea(
                attrs={"rows": 5, "placeholder": "One bullet point per line (e.g. Diplomacy and International Cooperation)"}
            ),
            "leadership_philosophy": forms.Textarea(
                attrs={"rows": 3, "placeholder": "Optional leadership philosophy or vision statement"}
            ),
            "photo_alt": forms.TextInput(attrs={"placeholder": "Descriptive alt text for photo"}),
            "display_order": forms.NumberInput(attrs={"min": 0}),
        }



class PartnerForm(forms.ModelForm):
    class Meta:
        model = Partner
        fields = [
            "name",
            "description",
            "website_url",
            "logo",
            "logo_alt",
            "display_order",
            "is_published",
        ]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Partner organization name"}),
            "description": forms.Textarea(attrs={"rows": 3, "placeholder": "Short description"}),
            "website_url": forms.URLInput(attrs={"placeholder": "https://example.com"}),
            "logo_alt": forms.TextInput(attrs={"placeholder": "Descriptive alt text for logo"}),
            "display_order": forms.NumberInput(attrs={"min": 0}),
        }