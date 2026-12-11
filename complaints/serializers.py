from rest_framework import serializers

from .models import Complaint
from .models import Complaint, Department


class ComplaintSerializer(serializers.ModelSerializer):
    class Meta:
        model = Complaint
        fields = [
            'id',
            'reference_code',
            'title',
            'description',
            'category',
            'location_name',
            'latitude',
            'longitude',
            'image',
            'status',
            'created_at',
        ]
from .models import Department


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ['id', 'name', 'description']

