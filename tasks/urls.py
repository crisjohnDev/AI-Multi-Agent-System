from django.urls import path
from .views import CreateTaskView, dashboard

urlpatterns = [
    path("create/", CreateTaskView.as_view()),
    path('', dashboard)
]