from django.contrib.auth import login as auth_login, authenticate
from rest_framework import generics, permissions, status, parsers
from rest_framework.parsers import BaseParser
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView
from .models import User, Ward
from .serializers import UserSerializer, RegisterSerializer, WardSerializer
from core.ai_assistant import CivicAssistant

class PlainTextParser(BaseParser):
    """Parse plain text request bodies as JSON.
    Expected to receive a JSON string in the body with content type text/plain.
    """
    media_type = 'text/plain'

    def parse(self, stream, media_type=None, parser_context=None):
        raw_data = stream.read().decode('utf-8')
        if not raw_data:
            return {}
        import json
        return json.loads(raw_data)

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (permissions.AllowAny,)
    serializer_class = RegisterSerializer
    parser_classes = [parsers.JSONParser, parsers.FormParser, parsers.MultiPartParser, PlainTextParser]

class UserDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_object(self):
        return self.request.user

class WardListView(generics.ListAPIView):
    queryset = Ward.objects.all()
    serializer_class = WardSerializer
    permission_classes = (permissions.AllowAny,)

class ContractorListView(generics.ListAPIView):
    queryset = User.objects.filter(role='CONTRACTOR')
    serializer_class = UserSerializer
    permission_classes = (permissions.IsAuthenticated,)

class ChatAssistantView(APIView):
    permission_classes = []  # Allow public for exploration, or change to IsAuthenticated

    def post(self, request):
        user_message = request.data.get('message')
        if not user_message:
            return Response({'error': 'Message is required'}, status=400)
        try:
            assistant = CivicAssistant()
            response = assistant.get_response(user_message)
            return Response({'response': response})
        except Exception as e:
            return Response({'error': str(e)}, status=500)

class SessionLoginView(TokenObtainPairView):
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        if response.status_code == status.HTTP_200_OK:
            username = request.data.get('username')
            password = request.data.get('password')
            user = authenticate(request, username=username, password=password)
            if user:
                auth_login(request, user)
                response.data['role'] = user.role
                response.data['username'] = user.username
        return response
