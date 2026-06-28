from django.shortcuts import render
from users.models import User
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializer import LoginSerializer

# Create your views here.


class LoginViewSet(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            return Response(serializer.validated_data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
