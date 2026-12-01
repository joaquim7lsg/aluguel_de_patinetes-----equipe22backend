from rest_framework import serializers
from .models import Patinete


class PatineteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patinete
        fields = [
            "id",
            "codigo",
            "modelo",
            "bateria_percentual",
            "em_uso",
            "localizacao",
            "total_km",
            "data_cadastro",
        ]
        read_only_fields = ["id", "data_cadastro"]

    def validate_bateria_percentual(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError(
                "A bateria deve estar entre 0 e 100."
            )
        return value