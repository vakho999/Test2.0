from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from tasks.views import TaskViewSet
from accounts.views import RegisterView, LogoutView
from rest_framework_simplejwt.views import TokenObtainPairView

router = DefaultRouter()
router.register("tasks", TaskViewSet, basename="tasks")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/register/", RegisterView.as_view()),
    path("api/auth/login/", TokenObtainPairView.as_view()),
    path("api/auth/logout/", LogoutView.as_view()),
    path("api/", include(router.urls)),
]
