from django.shortcuts import render
from rest_framework.generics import CreateAPIView, ListAPIView
from users.permissions import IsMember, IsOwner
from .serializers import MakePaymentSerializer, PaymentHistorySerializer
from rest_framework.permissions import IsAuthenticated
from .models import Payment


# Create your views here.

class MakePaymentView(CreateAPIView):
    serializer_class = MakePaymentSerializer
    permission_classes = [IsAuthenticated]

class MyPaymentHistoryView(ListAPIView):
    serializer_class = PaymentHistorySerializer
    permission_classes = [IsAuthenticated, IsMember]

    def get_queryset(self):
        return Payment.objects.filter(user=self.request.user)

class PaymentListView(ListAPIView):
    serializer_class = PaymentHistorySerializer
    permission_classes = [IsAuthenticated, IsOwner]

    def get_queryset(self):
        queryset = Payment.objects.all()
        status = self.request.query_params.get('status')
        if status:
            queryset = queryset.filter(status=status)
        return queryset

        