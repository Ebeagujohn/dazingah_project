from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        MAIN_ADMIN = 'MAIN_ADMIN', 'Main Administrator'
        SITE_MANAGER = 'SITE_MANAGER', 'Site Manager'

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.SITE_MANAGER,
    )
    phone = models.CharField(max_length=20, blank=True)
    created_by = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='created_managers',
        help_text='The Main Administrator who created this account.',
    )

    def save(self, *args, **kwargs):
        # Ensure Django superusers always default to MAIN_ADMIN
        if self.is_superuser:
            self.role = self.Role.MAIN_ADMIN
        super().save(*args, **kwargs)

    @property
    def is_main_admin(self):
        return self.role == self.Role.MAIN_ADMIN or self.is_superuser

    @property
    def is_site_manager(self):
        return self.role == self.Role.SITE_MANAGER

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"