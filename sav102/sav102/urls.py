from django.urls import path
from records import views

urlpatterns = [
    path('add', views.add_record),
    path('show', views.show_records),
]