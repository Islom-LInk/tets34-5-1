from rest_framework.routers import DefaultRouter
from apps.rara.views import TodoViewSet


router = DefaultRouter()
router.register(r'islom', TodoViewSet, basename='islom')

urlpatterns = router.urls