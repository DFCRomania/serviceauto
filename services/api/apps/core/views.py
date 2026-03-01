from rest_framework import viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response

from .models import Location
from .permissions import allowed_location_ids, is_super_admin
from .serializers import LocationSerializer


@api_view(['GET'])
@permission_classes([AllowAny])
def health(_: object) -> Response:
    return Response({'status': 'ok'})


class LocationViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = LocationSerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        queryset = Location.objects.select_related('company').all()
        user = self.request.user
        if is_super_admin(user):
            return queryset
        location_ids = allowed_location_ids(user)
        if not location_ids:
            return queryset.none()
        return queryset.filter(id__in=location_ids)
