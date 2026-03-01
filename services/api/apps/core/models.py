from django.conf import settings
from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Company(TimeStampedModel):
    name = models.CharField(max_length=255)

    def __str__(self) -> str:
        return self.name


class Location(TimeStampedModel):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='locations')
    name = models.CharField(max_length=255)
    address = models.TextField(blank=True)

    def __str__(self) -> str:
        return f'{self.company.name} - {self.name}'


class UserRole(models.TextChoices):
    SUPER_ADMIN = 'SUPER_ADMIN', 'Super admin'
    LOCATION_ADMIN = 'LOCATION_ADMIN', 'Location admin'
    MECHANIC = 'MECHANIC', 'Mechanic'
    SALES = 'SALES', 'Sales'
    CUSTOMER = 'CUSTOMER', 'Customer'


class UserLocation(TimeStampedModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='user_locations')
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='user_locations')
    location = models.ForeignKey(
        Location,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='user_locations',
    )
    role = models.CharField(max_length=24, choices=UserRole.choices)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=('user', 'company', 'location', 'role'), name='uniq_user_company_location_role')
        ]

    def __str__(self) -> str:
        location = self.location.name if self.location else 'ALL'
        return f'{self.user.username} - {self.role} - {location}'
