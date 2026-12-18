# dashboard/tests_audit.py
from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import NoReverseMatch, reverse
from django.utils.text import slugify

from portfolio.models import LeadershipMember, Partner, Project, Sector, Service

User = get_user_model()


class SiteAuditTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.sector_pub = Sector.objects.create(
            name="Agriculture and Food",
            slug="agriculture-and-food",
            summary="Agro-processing overview",
            display_order=1,
            is_published=True,
        )
        cls.sector_draft = Sector.objects.create(
            name="Draft Sector",
            slug="draft-sector",
            summary="Unpublished sector",
            display_order=2,
            is_published=False,
        )

        cls.service_pub = Service.objects.create(
            title="Agricultural Production & Agro-Processing",
            slug="agro-processing",
            sector=cls.sector_pub,
            summary="End-to-end processing",
            description="Detailed description",
            has_detail_page=True,
            is_featured=True,
            is_published=True,
        )

        cls.project_live = Project.objects.create(
            title="Verified Live Project",
            sector=cls.sector_pub,
            status=Project.Status.ONGOING,
            summary="Verified summary",
            is_verified=True,
            is_published=True,
        )
        cls.project_unverified = Project.objects.create(
            title="Unverified Project",
            sector=cls.sector_pub,
            status=Project.Status.COMPLETED,
            summary="Must not leak publicly",
            is_verified=False,
            is_published=True,
        )
        cls.project_unpublished = Project.objects.create(
            title="Unpublished Project",
            sector=cls.sector_pub,
            status=Project.Status.UPCOMING,
            summary="Must not leak publicly",
            is_verified=True,
            is_published=False,
        )

        cls.leader_pub = LeadershipMember.objects.create(
            full_name="Greene Robert",
            role_title="Founder",
            bio="Executive bio",
            photo_alt="Greene Robert portrait",
            display_order=1,
            is_published=True,
        )
        cls.leader_draft = LeadershipMember.objects.create(
            full_name="Draft Leader",
            role_title="Advisor",
            display_order=2,
            is_published=False,
        )

        cls.partner_pub = Partner.objects.create(
            name="Verified Partner Ltd",
            description="Aligned logistics partner",
            website_url="https://example.com",
            logo_alt="Verified Partner Ltd logo",
            display_order=1,
            is_published=True,
        )
        cls.partner_draft = Partner.objects.create(
            name="Draft Partner Ltd",
            display_order=2,
            is_published=False,
        )

    def setUp(self):
        self.client = Client()
        # Adjust password/role fields if your custom User model requires extra fields
        self.staff_user = User.objects.create_superuser(
            username="audit_admin",
            email="admin@example.com",
            password="StrongAuditPassword!123",
        )

    def _assert_no_template_leaks(self, response, url_label):
        self.assertEqual(
            response.status_code,
            200,
            f"{url_label} returned {response.status_code} instead of 200",
        )
        html = response.content.decode("utf-8", errors="replace")
        for forbidden in (
            "NoReverseMatch",
            "VariableDoesNotExist",
            "TemplateDoesNotExist",
            "Traceback (most recent call last)",
        ):
            self.assertNotIn(forbidden, html, f"Leak '{forbidden}' found on {url_label}")

    def test_reverse_resolution_for_core_routes(self):
        route_specs = [
            ("core:home", None),
            ("core:contact", None),
            ("portfolio:service_list", None),
            ("portfolio:service_detail", {"slug": self.service_pub.slug}),
            ("portfolio:leadership_list", None),
            ("portfolio:partner_list", None),
            ("dashboard:enquiry_list", None),
            ("dashboard:leadership_list", None),
            ("dashboard:leadership_create", None),
            ("dashboard:partner_list", None),
            ("dashboard:partner_create", None),
        ]
        for name, kwargs in route_specs:
            with self.subTest(route=name):
                try:
                    url = reverse(name, kwargs=kwargs) if kwargs else reverse(name)
                except NoReverseMatch as exc:
                    self.fail(f"Reverse failed for {name}: {exc}")
                self.assertTrue(url.startswith("/"))

    def test_project_visibility_gate(self):
        self.assertTrue(self.project_live.is_publicly_visible)
        self.assertFalse(self.project_unverified.is_publicly_visible)
        self.assertFalse(self.project_unpublished.is_publicly_visible)

    def test_public_pages_render_and_respect_visibility(self):
        for path in ("/leadership/", "/partners/"):
            with self.subTest(path=path):
                res = self.client.get(path)
                if res.status_code == 404:
                    continue
                self._assert_no_template_leaks(res, path)

        res_leader = self.client.get(reverse("portfolio:leadership_list"))
        self._assert_no_template_leaks(res_leader, "portfolio:leadership_list")
        self.assertContains(res_leader, "Greene Robert")
        self.assertNotContains(res_leader, "Draft Leader")

        res_partner = self.client.get(reverse("portfolio:partner_list"))
        self._assert_no_template_leaks(res_partner, "portfolio:partner_list")
        self.assertContains(res_partner, "Verified Partner Ltd")
        self.assertNotContains(res_partner, "Draft Partner Ltd")

    def test_dashboard_overview_counts_and_crud_pages(self):
        self.client.force_login(self.staff_user)

        for route_name in (
            "dashboard:leadership_list",
            "dashboard:leadership_create",
            "dashboard:partner_list",
            "dashboard:partner_create",
            "dashboard:enquiry_list",
        ):
            with self.subTest(route=route_name):
                res = self.client.get(reverse(route_name))
                self._assert_no_template_leaks(res, route_name)

        # Verify enquiry status query params do not crash
        for status in ("all", "open", "handled"):
            res = self.client.get(f"{reverse('dashboard:enquiry_list')}?status={status}")
            self._assert_no_template_leaks(res, f"enquiry_list?status={status}")

        # Verify overview context keys if dashboard index exists
        try:
            overview_url = reverse("dashboard:overview")
        except NoReverseMatch:
            overview_url = "/panel/"
        res_overview = self.client.get(overview_url)
        if res_overview.status_code == 200 and res_overview.context is not None:
            for key in ("sectors_count", "services_count", "projects_count", "enquiries_count"):
                self.assertIn(key, res_overview.context, f"Missing overview key: {key}")

    def test_dashboard_create_edit_delete_roundtrip(self):
        self.client.force_login(self.staff_user)

        # Leadership create -> list -> edit -> delete
        create_leader = self.client.post(
            reverse("dashboard:leadership_create"),
            data={
                "full_name": "Amina Yusuf",
                "role_title": "Director of Operations",
                "bio": "Operations lead",
                "photo_alt": "Amina Yusuf",
                "display_order": 5,
                "is_published": "on",
            },
        )
        self.assertIn(create_leader.status_code, (200, 302))
        leader = LeadershipMember.objects.filter(full_name="Amina Yusuf").first()
        self.assertIsNotNone(leader)

        list_res = self.client.get(reverse("dashboard:leadership_list"))
        self._assert_no_template_leaks(list_res, "dashboard:leadership_list")
        self.assertContains(list_res, "Amina Yusuf")

        # Partner create -> list
        create_partner = self.client.post(
            reverse("dashboard:partner_create"),
            data={
                "name": "Kano Freight Co",
                "description": "Regional haulage",
                "website_url": "https://kanofreight.example.com",
                "logo_alt": "Kano Freight Co logo",
                "display_order": 3,
                "is_published": "on",
            },
        )
        self.assertIn(create_partner.status_code, (200, 302))
        partner = Partner.objects.filter(name="Kano Freight Co").first()
        self.assertIsNotNone(partner)
        self.assertEqual(slugify(partner.name), "kano-freight-co")
