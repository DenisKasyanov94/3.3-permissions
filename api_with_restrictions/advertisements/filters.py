from django_filters import rest_framework as filters
import django_filters
from .models import Advertisement

from advertisements.models import Advertisement


class AdvertisementFilter(django_filters.FilterSet):
    created_at = django_filters.DateFromToRangeFilter()

    class Meta:
        model = Advertisement
        fields = ['status', 'created_at']


