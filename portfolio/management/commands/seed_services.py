from django.core.management.base import BaseCommand
from django.utils.text import slugify
from portfolio.models import Sector, Service

INITIAL_SERVICES = [
    {
        "title": "Energy & Power Supply Solutions",
        "sector_name": "Energy",
        "summary": "Reliable energy generation, supply, and petroleum/fuel distribution support.",
        "description": (
            "Structured energy and power solutions covering conventional and renewable energy "
            "initiatives as well as oil, gas, and petroleum product supply operations."
        ),
        "has_detail_page": True,
        "is_featured": True,
        "is_published": False,
    },
    {
        "title": "Agricultural Production & Agro-Processing",
        "sector_name": "Agriculture and Food",
        "summary": "Farm production, food processing, and supply of food and non-alcoholic beverage lines.",
        "description": (
            "End-to-end agricultural production, post-harvest processing, and distribution "
            "focused on quality food products and non-alcoholic beverages."
        ),
        "has_detail_page": True,
        "is_featured": True,
        "is_published": False,
    },
    {
        "title": "Real Estate Development & Property Management",
        "sector_name": "Real Estate",
        "summary": "Acquisition, development, leasing, sale, and ongoing management of properties.",
        "description": (
            "Comprehensive real estate services spanning land/property acquisition, development, "
            "leasing, sales, and structured property management."
        ),
        "has_detail_page": True,
        "is_featured": False,
        "is_published": False,
    },
    {
        "title": "Freight, Transport & Supply-Chain Logistics",
        "sector_name": "Transport and Logistics",
        "summary": "Road and rail transport, warehousing, courier services, and logistics coordination.",
        "description": (
            "Dependable transport and logistics operations including road and rail movement, "
            "warehousing, courier handling, and supply-chain execution."
        ),
        "has_detail_page": True,
        "is_featured": True,
        "is_published": False,
    },
    {
        "title": "Civil Engineering & Construction Works",
        "sector_name": "Construction and Engineering",
        "summary": "Building works, roads, civil engineering, design, installation, and maintenance.",
        "description": (
            "Execution of building and road infrastructure, civil engineering works, technical "
            "design, equipment installation, and ongoing maintenance."
        ),
        "has_detail_page": True,
        "is_featured": False,
        "is_published": False,
    },
    {
        "title": "Procurement, Sourcing & Import/Export Trade",
        "sector_name": "Procurement and Trade",
        "summary": "Sourcing, purchasing, supply, import, export, and distribution of goods and equipment.",
        "description": (
            "Strategic procurement and commercial trade covering domestic sourcing, import and export "
            "operations, and distribution of industrial goods and equipment."
        ),
        "has_detail_page": True,
        "is_featured": False,
        "is_published": False,
    },
    {
        "title": "Solid Minerals & Natural Resource Value Chain",
        "sector_name": "Natural Resources",
        "summary": "Solid minerals exploration, processing, marketing, and value-chain support.",
        "description": (
            "Structured participation across solid minerals exploration, processing, marketing, "
            "and related natural resource value-chain activities."
        ),
        "has_detail_page": False,
        "is_featured": False,
        "is_published": False,
    },
    {
        "title": "Boreholes, Drilling & Water Resource Engineering",
        "sector_name": "Water and Geoscience",
        "summary": "Geoscientific surveys, borehole drilling, water resources, and geo-engineering.",
        "description": (
            "Technical geoscientific surveys, borehole drilling, water resource development, "
            "and geo-engineering services."
        ),
        "has_detail_page": False,
        "is_featured": False,
        "is_published": False,
    },
    {
        "title": "Environmental & Waste Management Services",
        "sector_name": "Environment and Waste",
        "summary": "Environmental assessments, monitoring, sanitation, and waste treatment/recycling.",
        "description": (
            "Environmental impact assessments and monitoring, sanitation operations, and safe "
            "waste collection, treatment, recycling, and disposal."
        ),
        "has_detail_page": False,
        "is_featured": False,
        "is_published": False,
    },
]


class Command(BaseCommand):
    help = "Seeds initial service records linked to business sectors (draft/unpublished until approved)."

    def handle(self, *args, **options):
        created_count = 0
        for item in INITIAL_SERVICES:
            slug = slugify(item["title"])
            sector = Sector.objects.filter(name__iexact=item["sector_name"]).first()

            service, created = Service.objects.get_or_create(
                slug=slug,
                defaults={
                    "title": item["title"],
                    "sector": sector,
                    "summary": item["summary"],
                    "description": item["description"],
                    "has_detail_page": item["has_detail_page"],
                    "is_featured": item["is_featured"],
                    "is_published": item["is_published"],
                },
            )
            if created:
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f"Created service: {service.title}"))
            else:
                self.stdout.write(f"Service already exists: {service.title}")

        self.stdout.write(self.style.SUCCESS(f"Done. {created_count} new service(s) added."))
