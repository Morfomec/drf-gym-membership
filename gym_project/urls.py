from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from django.urls import path, include
from users.views import RegisterView, UserListView
from django.contrib import admin
from payments.views import MakePaymentView
from memberships.views import MyMembershipView, MembershipPlanListView
from payments.views import MyPaymentHistoryView, PaymentListView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    # path('accounts/', include('django.contrib.auth.urls')),
    path('admin/', admin.site.urls),

    path('signup/', RegisterView.as_view()),
    path('login/', TokenObtainPairView.as_view()),
    path('refresh/', TokenRefreshView.as_view()),
    path('plans/', MembershipPlanListView.as_view()),
    path('make-payment/', MakePaymentView.as_view()),
    path('my-membership/', MyMembershipView.as_view()),
    path('my-payment-history/', MyPaymentHistoryView.as_view()),
    path('users/', UserListView.as_view()),
    path('payments/', PaymentListView.as_view()),

    path('api/scheme/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),

]
