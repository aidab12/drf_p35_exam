from random import randint

from rest_framework.generics import CreateAPIView
from rest_framework.response import Response
from rest_framework.views import APIView
from apps.models import User
from apps.serializers.serializers import RegisterModelSerializer
from apps.tasks import send_sms_code


class UserCheckPhoneAPIView(APIView):
    def get(self, request, phone):
        is_exist = User.objects.filter(phone=phone).exists()
        if not is_exist:
            code = randint(1000, 9999)
            send_sms_code.enqueue(phone, code)
        return Response({'data': {'is_exist': is_exist}})


class RegisterAPIView(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterModelSerializer

    def perform_create(self, serializer):
        serializer.save()
        # send_email # celery
