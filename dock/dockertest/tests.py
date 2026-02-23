from django.test import TestCase


class HomePageTests(TestCase):
    def test_homepage_works(self) -> None:
        res = self.client.get("/")
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "Hello, Django")
