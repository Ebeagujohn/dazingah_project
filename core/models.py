from django.db import models
from django.utils import timezone


class SiteSettings(models.Model):
    """Singleton-style configuration for corporate profile, contact details, and homepage copy."""
    company_name = models.CharField(
        max_length=200,
        default="Dazingah Icons Concepts Limited",
    )
    cac_number = models.CharField(
        max_length=50,
        default="9181878",
        verbose_name="CAC Registration Number",
    )
    email = models.EmailField(default="dazingahiconsconcept@gmail.com")
    phone = models.CharField(max_length=30, default="+234 703 706 8376")
    secondary_phone = models.CharField(max_length=30, blank=True)
    office_address = models.TextField(blank=True)
    business_hours = models.CharField(max_length=200, blank=True)
    map_embed_url = models.URLField(
        blank=True,
        help_text="Only populated when a verified office address is supplied (FR-76).",
    )

    # Homepage & About Us content (FR-10, FR-11, FR-15, FR-20, FR-21)
    hero_headline = models.CharField(
        max_length=200,
        default="Delivering Multi-Sector Excellence Across Industry and Infrastructure",
    )
    hero_subheadline = models.TextField(
        blank=True,
        default=(
            "Dazingah Icons Concepts Limited is a registered Nigerian enterprise "
            "delivering reliable solutions across energy, agriculture, real estate, "
            "logistics, construction, procurement, natural resources, water, and environmental services."
        ),
    )
    hero_cta_text = models.CharField(max_length=60, default="Request a Consultation")
    about_profile = models.TextField(blank=True)
    vision = models.TextField(blank=True)
    mission = models.TextField(blank=True)
    core_values = models.TextField(
        blank=True,
        help_text="Enter core values separated by new lines.",
    )

    # Optional section visibility toggles (FR-62)
    show_leadership_page = models.BooleanField(default=False)
    show_partners_page = models.BooleanField(default=False)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"

    def save(self, *args, **kwargs):
        # Enforce a single settings record (pk=1)
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self):
        return f"{self.company_name} — Site Settings"


class Enquiry(models.Model):
    """Stores contact form submissions from visitors (FR-71 to FR-75, FR-82)."""
    full_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    company = models.CharField(max_length=150, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    is_handled = models.BooleanField(default=False)
    handled_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Enquiry"
        verbose_name_plural = "Enquiries"

    def mark_handled(self, handled=True):
        self.is_handled = handled
        self.handled_at = timezone.now() if handled else None
        self.save(update_fields=["is_handled", "handled_at"])

    def __str__(self):
        return f"{self.subject} — {self.full_name} ({self.email})"