from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class RoleAndStaffManagementTests(TestCase):
    def setUp(self):
        self.main_admin = User.objects.create_user(
            username="mainadmin",
            password="StrongAdminPassword123!",
            role=User.Role.MAIN_ADMIN,
        )
        self.site_manager = User.objects.create_user(
            username="sitemanager1",
            password="StrongManagerPassword123!",
            role=User.Role.SITE_MANAGER,
            created_by=self.main_admin,
        )

    def test_unauthenticated_user_redirected_from_dashboard(self):
        response = self.client.get(reverse("dashboard:overview"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("accounts:login"), response.url)

    def test_site_manager_can_access_dashboard_but_blocked_from_staff_management(self):
        self.client.login(username="sitemanager1", password="StrongManagerPassword123!")

        dash_response = self.client.get(reverse("dashboard:overview"))
        self.assertEqual(dash_response.status_code, 200)

        staff_list_response = self.client.get(reverse("accounts:staff_list"))
        self.assertEqual(staff_list_response.status_code, 403)

        create_response = self.client.post(
            reverse("accounts:create_site_manager"),
            {
                "first_name": "Unauthorized",
                "last_name": "Create",
                "username": "rogue_mgr",
                "email": "rogue@example.com",
                "password": "AnotherPassword123!",
                "confirm_password": "AnotherPassword123!",
                "is_active": True,
            },
        )
        self.assertEqual(create_response.status_code, 403)
        self.assertFalse(User.objects.filter(username="rogue_mgr").exists())

    def test_main_admin_can_create_site_manager(self):
        self.client.login(username="mainadmin", password="StrongAdminPassword123!")

        response = self.client.post(
            reverse("accounts:create_site_manager"),
            {
                "first_name": "Content",
                "last_name": "Lead",
                "username": "content_lead",
                "email": "lead@dazingah.example",
                "phone": "+2348000000000",
                "password": "ManagerPassword123!",
                "confirm_password": "ManagerPassword123!",
                "is_active": True,
            },
        )
        self.assertEqual(response.status_code, 302)
        created = User.objects.get(username="content_lead")
        self.assertEqual(created.role, User.Role.SITE_MANAGER)
        self.assertEqual(created.created_by, self.main_admin)
