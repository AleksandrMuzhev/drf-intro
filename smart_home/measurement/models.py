from django.db import models

class Sensor(models.Model):
    """
    Модель датчика
    name - название датчика
    description - описание датчика (необязательное поле)
    """
    name = models.CharField(max_length=100, verbose_name='Название')
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name='Описание'
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Датчик'
        verbose_name_plural = 'Датчики'


class Measurement(models.Model):
    """
    Модель измерения температуры
    sensor - ссылка на датчик, который сделал измерение
    temperature - значение температуры
    created_at - дата и время измерения (автоматически устанавливается при создании)
    """
    sensor = models.ForeignKey(
        Sensor,
        on_delete=models.CASCADE,
        related_name='measurements'
    )
    temperature = models.DecimalField(max_digits=5, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    # Добавляем новое поле для изображения
    image = models.ImageField(
        upload_to='measurements/',
        null=True,
        blank=True,
        verbose_name='Изображение'
    )

    def __str__(self):
        return f'{self.sensor.name} - {self.temperature}°C'

    class Meta:
        verbose_name = 'Измерение'
        verbose_name_plural = 'Измерения'