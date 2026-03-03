from rest_framework import serializers
from .models import Payment
from memberships.models import MembershipPlan, UserMembership
from datetime import date, timedelta


class MakePaymentSerializer(serializers.Serializer):
    plan_id = serializers.IntegerField()

    def validate(self, data):
        try:

            plan = MembershipPlan.objects.get(id=data['plan_id'])
        except MembershipPlan.DoesNotExist:
            raise serializers.ValidationError("Invalid plan selected")
        return data

    def create(self, validated_data):
        user = self.context['request'].user
        plan = MembershipPlan.objects.get(id=validated_data['plan_id'])

        # create payment record
        payment = Payment.objects.create(
            user = user,
            plan = plan,
            amount = plan.price,
            status = 'SUCCESS'
        )

        today = date.today()
        
        membership, created = UserMembership.objects.get_or_create(
            user = user,
            defaults={
                'plan': plan,
                'start_date': today,
                'end_date' : today + timedelta(days=plan.duration_days),
                'is_active' : True
            }
        )

        # if already exist
        if not created:
            if membership.end_date > today:
                membership.end_date += timedelta(days=plan.duration_days)
            else:
                membership.start_date = today
                membership.end_date = today + timedelta(days=plan.duration_days)

            membership.plan = plan
            membership.is_active = True
            membership.save()

        return payment


class PaymentHistorySerializer(serializers.Serializer):
    plan_name = serializers.CharField(source='plan.name')

    class Meta:
        model = UserMembership
        fields = ['plan_name', 'start_date', 'end_date', 'is_active']