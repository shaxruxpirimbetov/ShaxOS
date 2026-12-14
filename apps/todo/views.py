from rest_framework import generics, permissions
from rest_framework.response import Response
from apps.user.permissions import IsMine
from .models import Todo
from .serializers import TodoSerializer, ToggleTodoSerializer

class TodoListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = TodoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        if self.request.user.is_authenticated and self.request.user.is_superuser:
            return Todo.objects.all()
        return Todo.objects.filter(user=self.request.user)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=self.request.user)
        return Response(serializer.data, status=201)

class TodoDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Todo.objects.all()
    serializer_class = TodoSerializer
    permission_classes = [IsMine]

class ToggleTodoAPIView(generics.UpdateAPIView):
    queryset = Todo.objects.all()
    serializer_class = ToggleTodoSerializer
    permission_classes = [IsMine]