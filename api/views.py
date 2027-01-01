from django.shortcuts import render
from api.models import *
from api.serializers import *
from rest_framework.viewsets import ModelViewSet


class ProductMVS(ModelViewSet):
    serializer_class = ProductSerializer
    queryset = Products.objects.all()