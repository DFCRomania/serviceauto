from .models import UserLocation, UserRole


def is_super_admin(user) -> bool:
    return UserLocation.objects.filter(user=user, role=UserRole.SUPER_ADMIN).exists()


def allowed_location_ids(user):
    if is_super_admin(user):
        return None
    return list(UserLocation.objects.filter(user=user, location__isnull=False).values_list('location_id', flat=True))
