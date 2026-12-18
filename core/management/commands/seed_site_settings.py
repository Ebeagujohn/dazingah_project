from django.core.management.base import BaseCommand
from core.models import SiteSettings


class Command(BaseCommand):
    help = "Populates SiteSettings with confirmed company details and draft placeholders for unapproved fields."

    def add_arguments(self, parser):
        parser.add_argument(
            "--force",
            action="store_true",
            help="Overwrite existing non-empty fields with default baseline values.",
        )

    def handle(self, *args, **options):
        force = options["force"]
        settings_obj = SiteSettings.get_solo()

        defaults = {
            "company_name": "Dazingah Icons Concepts Limited",
            "cac_number": "9181878",
            "email": "dazingahiconsconcept@gmail.com",
            "phone": "+234 703 706 8376",
            "office_address": "[DRAFT — Pending verified office address from client]",
            "business_hours": "[DRAFT — Pending approved business hours from client]",
            "hero_headline": "Delivering Multi-Sector Excellence Across Industry and Infrastructure",
            "hero_subheadline": (
                "Dazingah Icons Concepts Limited is a Nigerian private limited liability company "
                "incorporated under CAMA 2020 (CAC Reg. No. 9181878), serving clients, partners, "
                "and stakeholders across key commercial and industrial sectors."
            ),
            "hero_cta_text": "Request a Consultation",
            "about_profile": (
                "[DRAFT — Pending client-approved company profile]\n"
                "Dazingah Icons Concepts Limited (CAC Registration Number 9181878) is incorporated "
                "under the Companies and Allied Matters Act 2020 to operate across energy, agriculture "
                "and food, real estate, transport and logistics, construction and engineering, "
                "procurement and trade, natural resources, water and geoscience, and environment and waste."
            ),
            "vision": "[DRAFT — Pending client-approved vision statement]",
            "mission": "[DRAFT — Pending client-approved mission statement]",
            "core_values": (
                "[DRAFT — Pending client-approved core values]\n"
                "Integrity and Accountability\n"
                "Operational Excellence\n"
                "Safety and Regulatory Compliance\n"
                "Sustainable Value Creation"
            ),
        }

        updated_fields = []
        for field_name, default_value in defaults.items():
            current_val = getattr(settings_obj, field_name)
            if force or not current_val:
                setattr(settings_obj, field_name, default_value)
                updated_fields.append(field_name)

        if updated_fields:
            settings_obj.save()
            self.stdout.write(
                self.style.SUCCESS(f"Updated SiteSettings fields: {', '.join(updated_fields)}")
            )
        else:
            self.stdout.write("SiteSettings already populated; no fields changed.")
