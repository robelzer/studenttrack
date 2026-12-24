from django.urls import include, path
from rest_framework.routers import SimpleRouter
 
from . import views
 
router = SimpleRouter(trailing_slash=False)
router.register("students", views.StudentViewSet, basename="student")
 
urlpatterns = [
    path("", views.index, name="index"),
    path("api/register", views.register),
    path("api/login", views.login_view),
    path("api/logout", views.logout_view),
    path("api/me", views.me),
    path("api/", include(router.urls)),
]
