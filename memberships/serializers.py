from rest_framework import serializers
from .models import UserMembership, MembershipPlan


class UserMembershipSerializer(serializers.ModelSerializer):
    plan_name = serializers.CharField(source='plan.name', read_only=True)

    class Meta:
        model = UserMembership
        fields = ['plan_name', 'start_date', 'end_date', 'is_active']


class MembershipPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = MembershipPlan
        fields = ['id', 'name', 'price', 'duration_days']
