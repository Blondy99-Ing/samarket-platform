from django.urls import path
from .views import (
    UserCreateAPIView,
    UserListAPIView,
    UserLoginAPIView,
    OTPVerificationAPIView,
    ResendOTPAPIView,
    UserLogoutAPIView
)

urlpatterns = [
    # 👤 Gestion utilisateur
    path("create/", UserCreateAPIView.as_view(), name="create_user"),   # inscription
    path("", UserListAPIView.as_view(), name="list_users"),

    # 🔐 Authentification
    path("login/", UserLoginAPIView.as_view(), name="user_login"),
    path("verify-otp/", OTPVerificationAPIView.as_view(), name="verify_otp"),
    path("resend-otp/", ResendOTPAPIView.as_view(), name="resend_otp"),
    path("logout/", UserLogoutAPIView.as_view(), name="user_logout"),
]
