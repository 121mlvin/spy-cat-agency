from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import SpyCat, Mission, Target
from .serializers import (
    SpyCatSerializer,
    SpyCatUpdateSerializer,
    MissionSerializer,
    MissionCreateSerializer,
    MissionAssignCatSerializer,
    TargetUpdateSerializer,
)


class SpyCatViewSet(viewsets.ModelViewSet):
    queryset = SpyCat.objects.all()
    serializer_class = SpyCatSerializer

    def get_serializer_class(self):
        if self.action == 'partial_update' or self.action == 'update':
            return SpyCatUpdateSerializer
        return SpyCatSerializer

    def destroy(self, request, *args, **kwargs):
        """Delete a spy cat"""
        instance = self.get_object()
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class MissionViewSet(viewsets.ModelViewSet):
    queryset = Mission.objects.all().prefetch_related('targets')
    serializer_class = MissionSerializer

    def get_serializer_class(self):
        if self.action == 'create':
            return MissionCreateSerializer
        return MissionSerializer

    def destroy(self, request, *args, **kwargs):
        """Delete a mission - only if not assigned to a cat"""
        mission = self.get_object()

        if mission.cat is not None:
            return Response(
                {'error': 'Cannot delete mission that is assigned to a cat'},
                status=status.HTTP_400_BAD_REQUEST
            )

        mission.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(detail=True, methods=['patch'], url_path='assign-cat')
    def assign_cat(self, request, pk=None):
        """Assign a cat to a mission"""
        mission = self.get_object()

        if mission.complete:
            return Response(
                {'error': 'Cannot assign cat to completed mission'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if mission.cat is not None:
            return Response(
                {'error': 'Mission already has a cat assigned'},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = MissionAssignCatSerializer(data=request.data)
        if serializer.is_valid():
            cat = SpyCat.objects.get(id=serializer.validated_data['cat_id'])
            mission.cat = cat
            mission.save()

            return Response(
                MissionSerializer(mission).data,
                status=status.HTTP_200_OK
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['patch'], url_path='complete')
    def complete_mission(self, request, pk=None):
        """Mark mission as complete"""
        mission = self.get_object()

        # Check if all targets are complete
        incomplete_targets = mission.targets.filter(complete=False)
        if incomplete_targets.exists():
            return Response(
                {'error': 'Cannot complete mission - not all targets are complete'},
                status=status.HTTP_400_BAD_REQUEST
            )

        mission.complete = True
        mission.save()

        return Response(
            MissionSerializer(mission).data,
            status=status.HTTP_200_OK
        )

    @action(detail=True, methods=['patch'], url_path='targets/(?P<target_id>[^/.]+)')
    def update_target(self, request, pk=None, target_id=None):
        """Update a specific target"""
        mission = self.get_object()
        target = get_object_or_404(Target, id=target_id, mission=mission)

        serializer = TargetUpdateSerializer(
            target,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)