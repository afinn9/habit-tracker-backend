from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, HabitViewSet, HabitLogViewSet

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'habits', HabitViewSet)
router.register(r'logs', HabitLogViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
