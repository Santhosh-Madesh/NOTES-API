from ntpath import exists
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Notes
from .serializer import NotesModelSerializer

class NoteAPIView(APIView):

    def get(self, request):

        notes = Notes.objects.all()
        serializer = NotesModelSerializer(notes, many=True)

        return Response(serializer.data)

    def post(self, request):

        serializer = NotesModelSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response({"detail":"Invalid JSON format"})


class NotesAPIView(APIView):

    def get(self, request, *args, **kwargs):

        try:
            pk = self.kwargs.get('pk')
            note = Notes.objects.get(pk=pk)

        except Exception as e:

            return Response({"details":f"Error: {e}"})

        serializer = NotesModelSerializer(note)

        return Response(serializer.data)

    def put(self, request, *args, **kwargs):

        try:

            pk = self.kwargs.get('pk')
            note = Notes.objects.get(pk=pk)

        except Exception as e:

            return Response({"details":f"Error: {e}"})

        serializer = NotesModelSerializer(note, data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response({"details":"Invalid JSON format"})

    def delete(self, request, *args, **kwwargs):

        try:
            pk = self.kwargs.get('pk')
            note = Notes.objects.get(pk=pk)

        except Exception as e:

            return Response({"details":f"Error: {e}"})

        note.delete()

        return Response({"detail":"Objects successfully deleted"})

