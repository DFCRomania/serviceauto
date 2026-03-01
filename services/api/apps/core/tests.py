from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient

from .models import Company, Location, UserLocation, UserRole


class HealthCheckTest(TestCase):
    def test_health_endpoint(self) -> None:
        response = self.client.get('/api/v1/health')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {'status': 'ok'})


class LocationScopeTest(TestCase):
    def setUp(self) -> None:
        self.company = Company.objects.create(name='Auto Service App')
        self.loc_a = Location.objects.create(company=self.company, name='Bucuresti', address='A')
        self.loc_b = Location.objects.create(company=self.company, name='Cluj', address='B')

        user_model = get_user_model()
        self.super_admin = user_model.objects.create_user(username='super_admin', password='pass1234')
        self.location_admin = user_model.objects.create_user(username='location_admin', password='pass1234')

        UserLocation.objects.create(
            user=self.super_admin,
            company=self.company,
            location=None,
            role=UserRole.SUPER_ADMIN,
        )
        UserLocation.objects.create(
            user=self.location_admin,
            company=self.company,
            location=self.loc_a,
            role=UserRole.LOCATION_ADMIN,
        )

    def test_super_admin_sees_all_locations(self) -> None:
        client = APIClient()
        client.force_authenticate(self.super_admin)

        response = client.get('/api/v1/locations/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['count'], 2)

    def test_location_admin_sees_only_own_location(self) -> None:
        client = APIClient()
        client.force_authenticate(self.location_admin)

        response = client.get('/api/v1/locations/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['count'], 1)
        self.assertEqual(response.json()['results'][0]['id'], self.loc_a.id)
