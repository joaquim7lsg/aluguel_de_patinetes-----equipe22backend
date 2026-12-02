from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework import viewsets
from rest_framework.decorators import action

from .models import Patinete
from .serializers import PatinetesSerializer

import json


@api_view(['GET'])
def patinetes_resumo(request):

    if request.method == 'GET':

        patinetes_em_uso = Patinete.objects.filter(em_uso=True)

        patinetes_em_uso_data = PatinetesSerializer(patinetes_em_uso, many = True)

        baterias = []
        for item in patinetes_em_uso_data.data:
            baterias.append(item["bateria_percentual"])


        media_bateria = sum(baterias)/len(baterias) if baterias else 0

        return Response(
        {
            "quantidade_em_uso": patinetes_em_uso.count(),
            "media_bateria_em_uso": round(media_bateria, 2),
        },
        status=status.HTTP_200_OK,
    )
    return Response(status=status.HTTP_400_BAD_REQUEST)


class PatineteViewSet(viewsets.ModelViewSet):
    serializer_class = PatinetesSerializer

    def get_queryset(self):
        queryset = Patinete.objects.all()

        em_uso = self.request.query_params.get('em_uso')

        if em_uso is not None:
            valor = em_uso.strip().lower()
            if valor in ('true', '1'):
                queryset = queryset.filter(em_uso=True)
            elif valor in ('false', '0'):
                queryset = queryset.filter(em_uso=False)

        bateria_minima = self.request.query_params.get("bateria_minima")
        if bateria_minima is not None:
            try:
                minimo = int(bateria_minima)
                queryset = queryset.filter(bateria_percentual__gte=minimo)
            except ValueError:
                pass

        return queryset

    @action(detail=True, methods=["get", 'post'])
    def iniciar_corrida(self, request, pk=None):
        patinete = self.get_object()

        if patinete.em_uso:
            return Response(
                {'detail': 'O patinete ja está  em uso.'},
                status=status.HTTP_409_CONFLICT,
            )

        if patinete.bateria_percentual < 15:
            return Response(
                {'detail': 'Bateria insuficiente para iniciar a corrida (mínimo de 15%).'},
                status=status.HTTP_409_CONFLICT,
            )

        patinete.em_uso = True
        patinete.save(update_fields=['em_uso'])

        serializer = self.get_serializer(patinete)
        return Response(serializer.data, status=status.HTTP_200_OK)
        