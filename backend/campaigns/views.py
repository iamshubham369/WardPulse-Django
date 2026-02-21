from rest_framework import viewsets, permissions, filters
from django.views.generic import ListView, DetailView
from .models import Campaign
from .serializers import CampaignSerializer

class CampaignViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Campaign.objects.all().order_by('-created_at')
    serializer_class = CampaignSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'category']

# Frontend Views
class CampaignListView(ListView):
    model = Campaign
    template_name = 'campaigns/list.html'
    context_object_name = 'campaigns'

class CampaignDetailView(DetailView):
    model = Campaign
    template_name = 'campaigns/detail.html'
    context_object_name = 'campaign'
    slug_field = 'slug'
