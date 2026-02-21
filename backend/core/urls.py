from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views

core_urls = [
    path('auth/register/', views.RegisterView.as_view(), name='register'),
    path('auth/login/', views.SessionLoginView.as_view(), name='token_obtain_pair'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/me/', views.UserDetailView.as_view(), name='user-detail'),
    path('wards/', views.WardListView.as_view(), name='ward-list'),
    path('contractors/', views.ContractorListView.as_view(), name='contractor-list'),
    path('assistant/chat/', views.ChatAssistantView.as_view(), name='assistant_chat'),
]

urlpatterns = [
    path('', include(core_urls)),
]
