from django.core.management.base import BaseCommand
from django.utils.text import slugify
from portfolio.models import Project, Sector

DRAFT_PROJECTS = [
    {
        "title": "Sample Draft Project — Infrastructure & Logistics",
        "sector_name": "Transport and Logistics",
        "status": Project.Status.ONGOING,
        "location": "[Pending Verified Location]",
        "summary": "Unverified placeholder record for dashboard testing only (hidden from public site).",
        "description": (
            "This draft record is intentionally unverified and unpublished so it never "
            "appears publicly until replaced with genuine client-approved project data."
        ),
        "is_verified": False,
        "is_featured": False,
        "is_published": False,
    },
    {
        "title": "Sample Draft Project — Agro & Commodity Supply",
        "sector_name": "Agriculture and Food",
        "status": Project.Status.UPCOMING,
        "location": "[Pending Verified Location]",
        "summary": "Unverified placeholder record for dashboard testing only (hidden from public site).",
        "description": (
            "This draft record is intentionally unverified and unpublished so it never "
            "appears publicly until replaced with genuine client-approved project data."
        ),
        "is_verified": False,
        "is_featured": False,
        "is_published": False,
    },
]


class Command(BaseCommand):
    help = "Seeds unverified, unpublished draft projects for testing dashboard workflows (FR-51)."

    def handle(self, *args, **options):
        created_count = 0
        for item in DRAFT_PROJECTS:
            slug = slugify(item["title"])
            sector = Sector.objects.filter(name__iexact=item["sector_name"]).first()

            project, created = Project.objects.get_or_create(
                slug=slug,
                defaults={
                    "title": item["title"],
                    "sector": sector,
                    "status": item["status"],
                    "location": item["location"],
                    "summary": item["summary"],
                    "description": item["description"],
                    "is_verified": item["is_verified"],
                    "is_featured": item["is_featured"],
                    "is_published": item["is_published"],
                },
            )
            if created:
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f"Created draft project: {project.title}"))
            else:
                self.stdout.write(f"Draft project already exists: {project.title}")

        self.stdout.write(self.style.SUCCESS(f"Done. {created_count} draft project(s) added."))
