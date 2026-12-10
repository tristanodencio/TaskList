from rest_framework.routers import DefaultRouter

from .views import TaskViewSet, UserViewSet

router = DefaultRouter()
router.register("tasks", TaskViewSet)
router.register("users", UserViewSet)

urlpatterns = router.urls