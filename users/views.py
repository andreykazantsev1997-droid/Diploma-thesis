from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
# Create your views here.

from .serializers import (
    PasswordChangeSerializer,
    UserProfileSerializer,
    UserRegisterSerializer,
)


class UserCreateView(generics.CreateAPIView):
    serializer_class = UserRegisterSerializer
    permission_classes = [permissions.AllowAny]


class UserMeView(generics.RetrieveUpdateAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user


class UserPasswordChangeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = PasswordChangeSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)

        request.user.set_password(serializer.validated_data["new_password"])
        request.user.save()
        return Response({"detail": "Пароль успешно обновлён."}, status=status.HTTP_200_OK)
