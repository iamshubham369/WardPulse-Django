from rest_framework import viewsets, permissions, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from core.models import Ward
from .models import Issue, IssueImage, Upvote, Comment, Rating
from .serializers import IssueSerializer, CommentSerializer, RatingSerializer
from django.db.models import Count

class IssueViewSet(viewsets.ModelViewSet):
    queryset = Issue.objects.all().order_by('-created_at')
    serializer_class = IssueSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'description', 'category', 'address']

    def get_permissions(self):
        if self.action in ['destroy', 'update', 'partial_update']:
            return [permissions.IsAuthenticated()]
        return super().get_permissions()

    def perform_destroy(self, instance):
        user = self.request.user
        if user.role == 'ADMIN' or (user.role == 'AUTHORITY' and instance.ward == user.ward) or instance.reported_by == user:
            instance.delete()
        else:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("You do not have permission to delete this issue.")

    def perform_update(self, serializer):
        user = self.request.user
        instance = self.get_object()
        if user.role == 'ADMIN' or (user.role == 'AUTHORITY' and instance.ward == user.ward) or instance.reported_by == user:
            serializer.save()
        else:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("You do not have permission to update this issue.")

    def perform_create(self, serializer):
        # Get ward ID from the request data
        ward_id = self.request.data.get('ward')
        if not ward_id:
            # Fallback to first ward if not provided (for safety, though frontend should send it)
            ward = Ward.objects.first()
        else:
            ward = Ward.objects.get(id=ward_id)
            
        # Force status to PENDING on creation as per flow
        issue = serializer.save(reported_by=self.request.user, ward=ward, status='PENDING')
        
        # Handle multiple images
        images = self.request.FILES.getlist('uploaded_images')
        for image in images:
            IssueImage.objects.create(issue=issue, image=image)

    @action(detail=True, methods=['post'])
    def upvote(self, request, pk=None):
        issue = self.get_object()
        upvote, created = Upvote.objects.get_or_create(issue=issue, user=request.user)
        if not created:
            upvote.delete()
            return Response({'status': 'unvoted'})
        return Response({'status': 'upvoted'})

    @action(detail=True, methods=['post'])
    def comment(self, request, pk=None):
        issue = self.get_object()
        serializer = CommentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(issue=issue, user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['patch'])
    def status_update(self, request, pk=None):
        issue = self.get_object()
        new_status = request.data.get('status')
        if new_status in dict(Issue.STATUS_CHOICES):
            issue.status = new_status
            if new_status == 'COMPLETED':
                issue.completed_at = timezone.now()
            issue.save()
            return Response({'status': 'updated'})
        return Response({'error': 'invalid status'}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'])
    def assign(self, request, pk=None):
        issue = self.get_object()
        contractor_id = request.data.get('contractor_id')
        try:
            from core.models import User
            contractor = User.objects.get(id=contractor_id, role='CONTRACTOR')
            issue.assigned_contractor = contractor
            issue.status = 'IN_PROGRESS'
            issue.save()
            return Response({'status': 'assigned'})
        except User.DoesNotExist:
            return Response({'error': 'contractor not found'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=True, methods=['post'])
    def rate(self, request, pk=None):
        issue = self.get_object()
        if issue.status != 'COMPLETED':
            return Response({'error': 'Issue must be completed before rating'}, status=status.HTTP_400_BAD_REQUEST)
        
        serializer = RatingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(issue=issue)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
