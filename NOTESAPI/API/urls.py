from django.urls import path
from .views import NoteAPIView, NotesAPIView

urlpatterns = [
    path("notes/", NoteAPIView.as_view(), name="note"),
    path("notes/<int:pk>/", NotesAPIView.as_view(), name="notes")
]