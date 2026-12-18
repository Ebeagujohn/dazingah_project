from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from .models import Project, Sector, Service


class PortfolioAndSeedTests(TestCase):
    def setUp(self):
        self.sector = Sector.objects.create(
            name="Energy",
            summary="Power and energy operations.",
            is_published=True,
        )
        self.service = Service.objects.create(
            title="Energy Advisory",
            sector=self.sector,
            summary="Strategic energy consulting.",
            description="Full advisory description.",
            is_featured=True,
            is_published=True,
        )
        self.live_project = Project.objects.create(
            title="Verified Live Project",
            sector=self.sector,
            status=Project.Status.ONGOING,
            summary="Verified and published project.",
            is_verified=True,
            is_published=True,
            is_featured=True,
        )
        self.unverified_project = Project.objects.create(
            title="Unverified Draft Project",
            sector=self.sector,
            status=Project.Status.COMPLETED,
            summary="Not yet verified.",
            is_verified=False,
            is_published=True,
            is_featured=True,
        )

    def test_only_verified_and_published_projects_show_publicly(self):
        response = self.client.get(reverse("portfolio:project_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.live_project.title)
        self.assertNotContains(response, self.unverified_project.title)

        detail_blocked = self.client.get(
            reverse("portfolio:project_detail", args=[self.unverified_project.slug])
        )
        self.assertEqual(detail_blocked.status_code, 404)

    def test_seed_sectors_command_creates_nine_sectors_idempotently(self):
        call_command("seed_sectors")
        # Includes 'Energy' from setUp + 8 remaining groups = 9 total
        self.assertEqual(Sector.objects.count(), 9)

        # Running a second time should not duplicate sectors
        call_command("seed_sectors")
        self.assertEqual(Sector.objects.count(), 9)
