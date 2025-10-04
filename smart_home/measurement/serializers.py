from rest_framework import serializers
from .models import Sensor, Measurement

class MeasurementSerializer(serializers.ModelSerializer):
    """
    Сериализатор для измерений температуры
    Используется для вложенного отображения в SensorDetailSerializer
    """
    class Meta:
        model = Measurement
        fields = ['sensor', 'temperature', 'created_at', 'image']


class MeasurementNestedSerializer(serializers.ModelSerializer):
    """
    Сериализатор для краткой информации о датчиках
    Используется для списка датчиков
    """
    class Meta:
        model = Measurement
        fields = ['temperature', 'created_at', 'image']

class SensorSerializer(serializers.ModelSerializer):
    """
    Сериализатор для краткой информации о датчиках
    Используется для списка датчиков
    """
    class Meta:
        model = Sensor
        fields = ['id', 'name', 'description']


class SensorDetailSerializer(serializers.ModelSerializer):
    measurements = MeasurementNestedSerializer(read_only=True, many=True)

    class Meta:
        model = Sensor
        fields = ['id', 'name', 'description', 'measurements']