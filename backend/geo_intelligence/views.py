from rest_framework import viewsets, permissions, response
from rest_framework.decorators import action
from core.models import Ward
from issues.models import Issue
from .models import Infrastructure
from .serializers import WardSerializer, IssueFeatureSerializer, InfrastructureSerializer

class WardViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Ward.objects.all()
    serializer_class = WardSerializer
    permission_classes = [permissions.AllowAny]

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return response.Response({
            "type": "FeatureCollection",
            "features": serializer.data
        })

class IssueFeatureViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Issue.objects.all()
    serializer_class = IssueFeatureSerializer
    permission_classes = [permissions.AllowAny]

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return response.Response({
            "type": "FeatureCollection",
            "features": serializer.data
        })

    @action(detail=False, methods=['get'])
    def nearby(self, request):
        lat = request.query_params.get('lat')
        lng = request.query_params.get('lng')
        radius_deg = 0.05
        
        if not lat or not lng:
            return response.Response({"error": "Latitude and longitude required"}, status=400)
            
        lat, lng = float(lat), float(lng)
        issues = Issue.objects.filter(
            latitude__range=(lat - radius_deg, lat + radius_deg),
            longitude__range=(lng - radius_deg, lng + radius_deg)
        )
                            
        serializer = self.get_serializer(issues, many=True)
        return response.Response({
            "type": "FeatureCollection",
            "features": serializer.data
        })

class InfrastructureViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Infrastructure.objects.all()
    serializer_class = InfrastructureSerializer
    permission_classes = [permissions.AllowAny]
    
    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return response.Response({
            "type": "FeatureCollection",
            "features": serializer.data
        })
