from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from apps.core.models import Company, Location, UserLocation, UserRole


class Command(BaseCommand):
    help = 'Seed initial company, locations and users with roles'

    def handle(self, *args, **options):
        company, _ = Company.objects.get_or_create(name='Auto Service App HQ')
        location_1, _ = Location.objects.get_or_create(
            company=company,
            name='Bucuresti Nord',
            defaults={'address': 'Str. Service 1'},
        )
        location_2, _ = Location.objects.get_or_create(
            company=company,
            name='Cluj Centru',
            defaults={'address': 'Str. Service 2'},
        )

        user_model = get_user_model()
        users = {
            'super_admin': user_model.objects.get_or_create(username='super_admin', defaults={'email': 'super@auto.local'})[0],
            'location_admin': user_model.objects.get_or_create(username='location_admin', defaults={'email': 'locadmin@auto.local'})[0],
            'mechanic': user_model.objects.get_or_create(username='mechanic', defaults={'email': 'mechanic@auto.local'})[0],
            'sales': user_model.objects.get_or_create(username='sales', defaults={'email': 'sales@auto.local'})[0],
            'customer': user_model.objects.get_or_create(username='customer', defaults={'email': 'customer@auto.local'})[0],
        }

        for user in users.values():
            if not user.has_usable_password():
                user.set_password('pass1234')
                user.save(update_fields=['password'])

        UserLocation.objects.get_or_create(
            user=users['super_admin'],
            company=company,
            location=None,
            role=UserRole.SUPER_ADMIN,
        )
        UserLocation.objects.get_or_create(
            user=users['location_admin'],
            company=company,
            location=location_1,
            role=UserRole.LOCATION_ADMIN,
        )
        UserLocation.objects.get_or_create(
            user=users['mechanic'],
            company=company,
            location=location_1,
            role=UserRole.MECHANIC,
        )
        UserLocation.objects.get_or_create(
            user=users['sales'],
            company=company,
            location=location_2,
            role=UserRole.SALES,
        )
        UserLocation.objects.get_or_create(
            user=users['customer'],
            company=company,
            location=location_1,
            role=UserRole.CUSTOMER,
        )

        self.stdout.write(self.style.SUCCESS('Seed complete: company, 2 locations, 5 users.'))
