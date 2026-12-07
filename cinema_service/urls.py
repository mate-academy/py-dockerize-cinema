from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path, reverse
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)
from rest_framework.response import Response
from rest_framework.views import APIView


class APIRootView(APIView):
    """Root API endpoint listing available service sections."""

    def get(self, request, *args, **kwargs):
        return Response(
            {
                "cinema": request.build_absolute_uri(
                    reverse("cinema:movie-list")
                ),
                "user": request.build_absolute_uri(
                    reverse("user:create")
                ),
            }
        )


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", APIRootView.as_view(), name="api-root"),
    path(
        "api/cinema/",
        include("cinema.urls", namespace="cinema"),
    ),
    path("api/user/", include("user.urls", namespace="user")),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/doc/swagger/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path(
        "api/doc/redoc/",
        SpectacularRedocView.as_view(url_name="schema"),
        name="redoc",
    ),
]

if settings.DEBUG:
    urlpatterns += [
        path("__debug__/", include("debug_toolbar.urls")),
    ]
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )
