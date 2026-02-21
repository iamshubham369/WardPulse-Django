from rest_framework import serializers
from core.models import Ward
from issues.models import Issue
from .models import Infrastructure

class WardSerializer(serializers.ModelSerializer):
    type = serializers.SerializerMethodField()
    geometry = serializers.SerializerMethodField()
    properties = serializers.SerializerMethodField()

    class Meta:
        model = Ward
        fields = ['type', 'geometry', 'properties']

    def get_type(self, obj):
        return "Feature"

    def get_geometry(self, obj):
        return obj.boundary_coordinates

    def get_properties(self, obj):
        return {
            "id": obj.id,
            "name": obj.name,
            "number": obj.number,
            "population": obj.population,
            "sustainability_score": obj.sustainability_score
        }

class IssueFeatureSerializer(serializers.ModelSerializer):
    type = serializers.SerializerMethodField()
    geometry = serializers.SerializerMethodField()
    properties = serializers.SerializerMethodField()

    class Meta:
        model = Issue
        fields = ['type', 'geometry', 'properties']

    def get_type(self, obj):
        return "Feature"

    def get_geometry(self, obj):
        return {
            "type": "Point",
            "coordinates": [obj.longitude, obj.latitude]
        }

    def get_properties(self, obj):
        return {
            "id": obj.id,
            "title": obj.title,
            "category": obj.category,
            "priority": obj.priority,
            "status": obj.status,
            "reported_at": obj.created_at
        }

class InfrastructureSerializer(serializers.ModelSerializer):
    type = serializers.SerializerMethodField()
    geometry = serializers.SerializerMethodField()
    properties = serializers.SerializerMethodField()

    class Meta:
        model = Infrastructure
        fields = ['type', 'geometry', 'properties']

    def get_type(self, obj):
        return "Feature"

    def get_geometry(self, obj):
        return obj.geometry_data

    def get_properties(self, obj):
        return {
            "id": obj.id,
            "name": obj.name,
            "type": obj.type,
            "condition_score": obj.condition_score,
            "last_maintenance_date": obj.last_maintenance_date
        }
