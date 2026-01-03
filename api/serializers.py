from rest_framework import serializers
from .models import SpyCat, Mission, Target
from .validators import validate_cat_breed


class SpyCatSerializer(serializers.ModelSerializer):
    class Meta:
        model = SpyCat
        fields = ['id', 'name', 'years_of_experience', 'breed', 'salary', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_breed(self, value):
        """Validate breed against TheCatAPI"""
        validate_cat_breed(value)
        return value


class SpyCatUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = SpyCat
        fields = ['salary']


class TargetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Target
        fields = ['id', 'name', 'country', 'notes', 'complete', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class TargetCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Target
        fields = ['name', 'country', 'notes']


class TargetUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Target
        fields = ['notes', 'complete']

    def validate(self, data):
        target = self.instance

        # Check if mission is complete
        if target.mission.complete:
            raise serializers.ValidationError(
                "Cannot update target - mission is already complete"
            )

        # Check if target is complete and trying to update notes
        if target.complete and 'notes' in data:
            raise serializers.ValidationError(
                "Cannot update notes - target is already complete"
            )

        return data


class MissionSerializer(serializers.ModelSerializer):
    targets = TargetSerializer(many=True, read_only=True)
    cat_name = serializers.CharField(source='cat.name', read_only=True)

    class Meta:
        model = Mission
        fields = ['id', 'cat', 'cat_name', 'complete', 'targets', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class MissionCreateSerializer(serializers.ModelSerializer):
    targets = TargetCreateSerializer(many=True)

    class Meta:
        model = Mission
        fields = ['targets']

    def validate_targets(self, value):
        if len(value) < 1:
            raise serializers.ValidationError("Mission must have at least 1 target")
        if len(value) > 3:
            raise serializers.ValidationError("Mission cannot have more than 3 targets")
        return value

    def create(self, validated_data):
        targets_data = validated_data.pop('targets')
        mission = Mission.objects.create(**validated_data)

        for target_data in targets_data:
            Target.objects.create(mission=mission, **target_data)

        return mission


class MissionAssignCatSerializer(serializers.Serializer):
    cat_id = serializers.IntegerField()

    def validate_cat_id(self, value):
        try:
            cat = SpyCat.objects.get(id=value)
        except SpyCat.DoesNotExist:
            raise serializers.ValidationError("Cat does not exist")

        # Check if cat already has an active mission
        active_missions = Mission.objects.filter(cat=cat, complete=False)
        if active_missions.exists():
            raise serializers.ValidationError(
                "Cat already has an active mission"
            )

        return value