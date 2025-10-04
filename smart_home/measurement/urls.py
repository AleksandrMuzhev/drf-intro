from django.urls import path
from . import views

urlpatterns = [
    # Маршрут для получения списка датчиков и создания нового датчика
    path('sensors/', views.SensorListCreateView.as_view(), name='sensors'),

    # Маршрут для получения детальной информации о датчике и его обновления
    # <pk> - это ID датчика
    path('sensors/<pk>/', views.SensorRetrieveUpdateView.as_view(), name='sensor_detail'),

    # Маршрут для добавления нового измерения температуры
    path('measurements/', views.MeasurementCreateView.as_view(), name='measurements'),
]