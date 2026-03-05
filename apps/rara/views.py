from django.shortcuts import render

# Create your views here.

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from .models import Todo
from .serializers import TodoSerializer


class TodoViewSet(viewsets.ModelViewSet):
    serializer_class = TodoSerializer

    def get_queryset(self):
        return Todo.objects.filter(is_deleted=False)

    # Soft delete
    def destroy(self, request, *args, **kwargs):
        todo = self.get_object()
        todo.is_deleted = True
        todo.save()
        return Response({"message": "Задача удалена (soft delete)."},
                        status=status.HTTP_204_NO_CONTENT)

    # POST /api/todos/{id}/complete/
    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        todo = self.get_object()
        todo.is_done = True
        todo.save()
        return Response({"message": "Задача выполнена."})

    # POST /api/todos/{id}/uncomplete/
    @action(detail=True, methods=['post'])
    def uncomplete(self, request, pk=None):
        todo = self.get_object()
        todo.is_done = False
        todo.save()
        return Response({"message": "Задача снова активна."})