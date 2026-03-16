from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Imagen
from .serializers import ImagenSerializer

# CRUD completo
class ImagenViewSet(viewsets.ModelViewSet):
    queryset         = Imagen.objects.all().order_by('-creado_en')
    serializer_class = ImagenSerializer

# Endpoint para Lambda
@api_view(['POST'])
def guardar_desde_lambda(request):
    serializer = ImagenSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)