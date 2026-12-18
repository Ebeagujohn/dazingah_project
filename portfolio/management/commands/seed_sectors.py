from django.core.management.base import BaseCommand
from django.utils.text import slugify
from portfolio.models import Sector

SECTOR_GROUPS = [
    {
        "order": 1,
        "name": "Energy",
        "summary": "Power generation and supply, renewable and non-renewable energy, oil, gas, and petroleum products.",
        "detailed_activities": (
            "Power generation and supply\n"
            "Renewable and non-renewable energy solutions\n"
            "Oil, gas, and petroleum products operations"
        ),
    },
    {
        "order": 2,
        "name": "Agriculture and Food",
        "summary": "Agricultural production, processing, distribution, food products, and non-alcoholic beverages.",
        "detailed_activities": (
            "Agricultural production\n"
            "Agro-processing and distribution\n"
            "Food products and non-alcoholic beverages"
        ),
    },
    {
        "order": 3,
        "name": "Real Estate",
        "summary": "Property acquisition, development, management, leasing, and sale.",
        "detailed_activities": (
            "Property acquisition and development\n"
            "Property management\n"
            "Leasing and sale of real estate assets"
        ),
    },
    {
        "order": 4,
        "name": "Transport and Logistics",
        "summary": "Road and rail transport, warehousing, courier, and supply-chain services.",
        "detailed_activities": (
            "Road and rail transport\n"
            "Warehousing and storage\n"
            "Courier and supply-chain services"
        ),
    },
    {
        "order": 5,
        "name": "Construction and Engineering",
        "summary": "Building works, roads, civil engineering, engineering design, installation, and maintenance.",
        "detailed_activities": (
            "Building works and roads\n"
            "Civil engineering\n"
            "Engineering design, installation, and maintenance"
        ),
    },
    {
        "order": 6,
        "name": "Procurement and Trade",
        "summary": "Sourcing, purchasing, supply, import, export, and distribution of goods, equipment, and services.",
        "detailed_activities": (
            "Sourcing, purchasing, and supply\n"
            "Import and export trade\n"
            "Distribution of goods, equipment, and services"
        ),
    },
    {
        "order": 7,
        "name": "Natural Resources",
        "summary": "Solid minerals exploration, processing, marketing, and related value-chain activities.",
        "detailed_activities": (
            "Solid minerals exploration\n"
            "Mineral processing and marketing\n"
            "Related natural resources value-chain activities"
        ),
    },
    {
        "order": 8,
        "name": "Water and Geoscience",
        "summary": "Geoscientific surveys, boreholes, drilling, water resources, and geo-engineering.",
        "detailed_activities": (
            "Geoscientific surveys\n"
            "Boreholes and drilling\n"
            "Water resources and geo-engineering"
        ),
    },
    {
        "order": 9,
        "name": "Environment and Waste",
        "summary": "Environmental assessments, monitoring, sanitation, waste collection, treatment, recycling, and disposal.",
        "detailed_activities": (
            "Environmental assessments and monitoring\n"
            "Sanitation services\n"
            "Waste collection, treatment, recycling, and disposal"
        ),
    },
]


class Command(BaseCommand):
    help = "Seeds the nine initial business sectors for Dazingah Icons Concepts Limited (FR-30)."

    def handle(self, *args, **options):
        created_count = 0
        for item in SECTOR_GROUPS:
            slug = slugify(item["name"])
            sector, created = Sector.objects.get_or_create(
                slug=slug,
                defaults={
                    "name": item["name"],
                    "summary": item["summary"],
                    "detailed_activities": item["detailed_activities"],
                    "display_order": item["order"],
                    "is_published": False,
                },
            )
            if created:
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f"Created sector: {sector.name}"))
            else:
                self.stdout.write(f"Sector already exists: {sector.name}")

        self.stdout.write(self.style.SUCCESS(f"Done. {created_count} new sector(s) added."))

