from rest_framework.generics import (
    ListCreateAPIView, 
    RetrieveUpdateAPIView, 
    CreateAPIView
)
from .models import Sensor, Measurement
from .serializers import (
    SensorSerializer, 
    SensorDetailSerializer, 
    MeasurementSerializer
)

class SensorListCreateView(ListCreateAPIView):
    """
    Обработчик для получения списка датчиков и создания нового датчика
    GET - возвращает список всех датчиков
    POST - создает новый датчик
    """
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer


class SensorRetrieveUpdateView(RetrieveUpdateAPIView):
    """
    Обработчик для получения детальной информации о датчике и его обновления
    GET - возвращает детальную информацию о датчике
    PATCH - частично обновляет датчик
    """
    queryset = Sensor.objects.all()
    serializer_class = SensorDetailSerializer


class MeasurementCreateView(CreateAPIView):
    """
    Обработчик для добавления нового измерения
    POST - создает новое измерение температуры
    """
    queryset = Measurement.objects.all()
    serializer_class = MeasurementSerializer