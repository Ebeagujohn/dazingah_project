from django.db import models
from django.utils.text import slugify
from .validators import validate_image_file


class Sector(models.Model):
    """Business sector representing registered activities (FR-30 to FR-32)."""
    name = models.CharField(max_length=150, unique=True)
    slug = models.SlugField(max_length=170, unique=True, blank=True)
    summary = models.TextField(
        help_text="Short overview displayed on cards and sector listings.",
    )
    detailed_activities = models.TextField(
        blank=True,
        help_text="Detailed scope/Memorandum of Association activities.",
    )
    image = models.ImageField(
        upload_to="sectors/",
        blank=True,
        null=True,
    )
    image_alt = models.CharField(
        max_length=200,
        blank=True,
        help_text="Descriptive alt text for accessibility (FR-91).",
    )
    display_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Service(models.Model):
    """Services offered by the company (FR-40 to FR-42)."""
    title = models.CharField(max_length=180)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    sector = models.ForeignKey(
        Sector,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="services",
    )
    summary = models.CharField(max_length=300)
    description = models.TextField()
    image = models.ImageField(
        upload_to="services/",
        blank=True,
        null=True,
    )
    image_alt = models.CharField(max_length=200, blank=True)
    has_detail_page = models.BooleanField(
        default=True,
        help_text="Enable or disable an individual detail view for this service (FR-41).",
    )
    is_featured = models.BooleanField(
        default=False,
        help_text="Display on the homepage featured services section (FR-13).",
    )
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["title"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            while Service.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class Project(models.Model):
    """Company project records; only verified & published projects appear publicly (FR-50 to FR-54)."""
    class Status(models.TextChoices):
        COMPLETED = "COMPLETED", "Completed"
        ONGOING = "ONGOING", "Ongoing"
        UPCOMING = "UPCOMING", "Upcoming"

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    sector = models.ForeignKey(
        Sector,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="projects",
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ONGOING,
    )
    location = models.CharField(max_length=180, blank=True)
    summary = models.TextField()
    description = models.TextField(blank=True)
    image = models.ImageField(
        upload_to="projects/",
        blank=True,
        null=True,
    )
    image_alt = models.CharField(max_length=200, blank=True)
    is_verified = models.BooleanField(
        default=False,
        help_text="Must be True before public display (FR-51).",
    )
    is_featured = models.BooleanField(
        default=False,
        help_text="Show in homepage project highlights when verified and published (FR-14).",
    )
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            while Project.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    @property
    def is_publicly_visible(self):
        return self.is_verified and self.is_published

    def __str__(self):
        return self.title


class LeadershipMember(models.Model):
    """Optional leadership profile shown only when approved and published (FR-60, FR-62)."""
    full_name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    role_title = models.CharField(max_length=250)
    short_summary = models.TextField(
        blank=True,
        help_text="Brief 2–3 sentence intro displayed on the Leadership listing card.",
    )
    bio = models.TextField(
        blank=True,
        help_text="Full executive biography displayed on the individual profile page.",
    )
    focus_areas = models.TextField(
        blank=True,
        help_text="Optional bullet points (one per line) for Professional Focus or Competencies.",
    )
    leadership_philosophy = models.TextField(
        blank=True,
        help_text="Optional leadership philosophy or vision quote highlighted on the detail page.",
    )
    photo = models.ImageField(upload_to="leadership/", blank=True, null=True)
    photo_alt = models.CharField(max_length=200, blank=True)
    display_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=False)

    class Meta:
        ordering = ["display_order", "full_name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.full_name)
            slug = base_slug
            counter = 1
            while LeadershipMember.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.full_name} — {self.role_title}"



class Partner(models.Model):
    """Optional partner record shown only when permitted and published (FR-61, FR-62)."""
    name = models.CharField(max_length=180)
    description = models.TextField(blank=True)
    website_url = models.URLField(blank=True)
    logo = models.ImageField(upload_to="partners/", blank=True, null=True)
    logo_alt = models.CharField(max_length=200, blank=True)
    display_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=False)

    class Meta:
        ordering = ["display_order", "name"]

    def __str__(self):
        return self.name