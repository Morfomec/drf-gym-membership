from rest_framework.generics import RetrieveAPIView, ListAPIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from users.permissions import IsMember
from .models import UserMembership, MembershipPlan
from .serializers import UserMembershipSerializer, MembershipPlanSerializer
from rest_framework.exceptions import NotFound

class MyMembershipView(RetrieveAPIView):
    serializer_class = UserMembershipSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        try:
            membership = UserMembership.objects.get(user=self.request.user)
        except UserMembership.DoesNotExist:
            raise NotFound("No active membership found.")

        if not membership.is_active:
            raise NotFound("No active membership found.")

        return membership

class MembershipPlanListView(ListAPIView):
    queryset = MembershipPlan.objects.all()
    serializer_class = MembershipPlanSerializer
    permission_classes = [AllowAny]