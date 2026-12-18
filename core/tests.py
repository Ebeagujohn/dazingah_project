from django.test import TestCase
from django.urls import reverse
from .models import Enquiry


class CorePagesAndEnquiryTests(TestCase):
    def test_public_core_pages_return_200(self):
        for route_name in ["core:home", "core:about", "core:contact", "robots_txt", "sitemap_xml"]:
            response = self.client.get(reverse(route_name))
            self.assertEqual(response.status_code, 200, f"Failed on route: {route_name}")

    def test_valid_enquiry_saved_to_database(self):
        response = self.client.post(
            reverse("core:contact"),
            {
                "full_name": "Amina Bello",
                "email": "amina@example.com",
                "phone": "+2347000000000",
                "company": "Bello Agro Ltd",
                "subject": "Supply Partnership",
                "message": "We would like to discuss agricultural supply opportunities.",
                "website_url": "",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Enquiry.objects.count(), 1)
        enquiry = Enquiry.objects.first()
        self.assertEqual(enquiry.full_name, "Amina Bello")
        self.assertFalse(enquiry.is_handled)

    def test_invalid_or_spam_enquiry_rejected(self):
        # Missing required fields
        bad_response = self.client.post(
            reverse("core:contact"),
            {
                "full_name": "",
                "email": "not-an-email",
                "subject": "",
                "message": "Hi",
                "website_url": "",
            },
        )
        self.assertEqual(bad_response.status_code, 200)
        self.assertEqual(Enquiry.objects.count(), 0)

        # Honeypot filled
        spam_response = self.client.post(
            reverse("core:contact"),
            {
                "full_name": "Bot Sender",
                "email": "bot@example.com",
                "subject": "Spam Subject",
                "message": "Automated spam message content here.",
                "website_url": "http://spam-link.example",
            },
        )
        self.assertEqual(spam_response.status_code, 200)
        self.assertEqual(Enquiry.objects.count(), 0)
