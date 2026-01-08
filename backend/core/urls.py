from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from api.views import SessionViewSet, BookingViewSet
from rest_framework_simplejwt.views import TokenObtainPairView

router = DefaultRouter()
router.register('sessions', SessionViewSet)
router.register('bookings', BookingViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/token/', TokenObtainPairView.as_view()),
]
