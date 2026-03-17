from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import ListAPIView, CreateAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView

from app.product.serializers import (
    CategoryCreateSerializer,
    TypesCreateSerializer,
    ProductSerializer,
)
from app.product.models import Category, Types, Product
from rest_framework import mixins, filters
from rest_framework.viewsets import GenericViewSet
from django_filters.rest_framework import DjangoFilterBackend
from app.paginatios import Pagination
from app.filters import ProductFilter
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import IsAuthenticated

class ProductCreateAPIView(CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]

class ProductAPI(mixins.ListModelMixin, 
                mixins.CreateModelMixin, 
                mixins.UpdateModelMixin, 
                mixins.RetrieveModelMixin, 
                mixins.DestroyModelMixin,
                GenericViewSet):
    queryset = Product.objects.all()
    pagination_class = Pagination
    filter_backends = [
        DjangoFilterBackend, 
        filters.SearchFilter, 
        filters.OrderingFilter
    ]
    filterset_class  = ProductFilter
    search_fields = ['title', 'description']
    ordering_fields = ['id', 'price', 'created_at']


    def get_serializer_class(self):
        if self.action in ["list", "retrieve"]:
            return ProductSerializer
        if self.action in ["create", "update", "partial_update"]:
            return ProductSerializer

class CategoryAPI(mixins.ListModelMixin, 
                mixins.CreateModelMixin, 
                mixins.UpdateModelMixin, 
                mixins.RetrieveModelMixin, 
                mixins.DestroyModelMixin,
                GenericViewSet):
    queryset = Category.objects.all()
    serializer_class = CategoryCreateSerializer

class TypesAPI(mixins.ListModelMixin, 
                mixins.CreateModelMixin, 
                mixins.UpdateModelMixin, 
                mixins.RetrieveModelMixin, 
                mixins.DestroyModelMixin,
                GenericViewSet):
    queryset = Types.objects.all()
    serializer_class = TypesCreateSerializer
# class CategoryAPIView(ListAPIView):
#     def post(self, request):
#         serializer = CategoryCreateSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class CategoryCreateAPIView(CreateAPIView):
#     queryset = Category.objects.all()
#     serializer_class = CategorySerializers

# class CategoryRetrieveAPIView(RetrieveAPIView):
#     queryset = Category.objects.all()
#     serializer_class = CategorySerializers

#     lookup_field = "uuid"
#     lookup_url_kwarg = "uuid"

#     def get_serializer(self):
#         ppx = super().get_serializer_context()
#         ppx["request"] = self.request
#         return ppx
    
# class CategoryUpdateAPIView(UpdateAPIView):
#     queryset = Category.objects.all()
#     serializer_class = CategorySerializers

#     lookup_field = "uuid"
#     lookup_url_kwarg = "uuid"

# class CategoryDeleteAPIView(DestroyAPIView):
#     queryset = Category.objects.all()
#     lookup_field = "uuid"
#     lookup_url_kwarg = "uuid"

# class TypesAPIView(ListAPIView):
#     queryset = Types.objects.all()
#     serializer_class = TypesSerilaizers
    
# class TypesCreateAPIView(CreateAPIView):
#     queryset = Types.objects.all()
#     serializer_class = TypesCreateSerializer

# class TypesRetrieveAPIView(RetrieveAPIView):
#     queryset = Types.objects.all()
#     serializer_class = TypesSerilaizers

#     lookup_field = "uuid"
#     lookup_url_kwarg = "uuid"

#     def get_serializer(self):
#         ttx = super().get_serializer_context()
#         ttx["request"] = self.request
#         return ttx
    
# class TypesUpdateAPIView(UpdateAPIView):
#     queryset = Types.objects.all()
#     serializer_class = TypesSerilaizers

#     lookup_field = "uuid"
#     lookup_url_kwarg = "uuid"

# class TypesDeleteAPIView(DestroyAPIView):
#     queryset = Types.objects.all()
#     lookup_field = "uuid"
#     lookup_url_kwarg = "uuid"


# class ProductAPIView(ListAPIView):
#     def post(self, request):
#         serializer = ProductCreateSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
# class ProductCreateAPIView(CreateAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductCreateSerializer

# class ProductRetrieveAPIView(RetrieveAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer

#     lookup_field = "uuid"
#     lookup_url_kwarg = "uuid"

#     def get_serializer(self):
#         ctx = super().get_serializer_context()
#         ctx["request"] = self.request
#         return ctx
    
# class ProductUpdateAPIView(UpdateAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer

#     lookup_field = "uuid"
#     lookup_url_kwarg = "uuid"

# class ProductDeleteAPIView(DestroyAPIView):
#     queryset = Product.objects.all()
#     lookup_field = "uuid"
#     lookup_url_kwarg = "uuid"

