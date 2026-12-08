from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    CommentViewSet, FollowViewSet, GroupViewSet, JWTRefreshView, JWTVerifyView,
    PostViewSet
)

router = DefaultRouter()
router.register('posts', PostViewSet, basename='posts')
router.register('groups', GroupViewSet, basename='groups')
router.register('follow', FollowViewSet, basename='follow')
router.register(
    r'posts/(?P<post_id>\d+)/comments', CommentViewSet, basename='comments'
)

urlpatterns = [
    path('v1/jwt/refresh/', JWTRefreshView.as_view(), name='jwt-refresh'),
    path('v1/jwt/verify/', JWTVerifyView.as_view(), name='jwt-verify'),
    path('v1/', include(router.urls)),
    path('v1/', include('djoser.urls.jwt')),
]
