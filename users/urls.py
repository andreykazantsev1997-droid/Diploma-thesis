from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import (
    UserCreateView,
    UserMeView,
    UserPasswordChangeView,
    PasswordResetView,
    PasswordResetConfirmView,
)

urlpatterns = [
    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("register/", UserCreateView.as_view(), name="user-register"),
    path("me/", UserMeView.as_view(), name="user-me"),
    path("set_password/", UserPasswordChangeView.as_view(), name="user-set-password"),
    path("reset_password/", PasswordResetView.as_view(), name="user-reset-password"),
    path(
        "reset_password_confirm/",
        PasswordResetConfirmView.as_view(),
        name="user-reset-password-confirm",
    ),
]
