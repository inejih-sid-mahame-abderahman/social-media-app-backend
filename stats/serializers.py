from rest_framework import serializers
from .models import Interaction, Feature
from django.contrib.auth.models import User

class FeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feature
        fields = ['id', 'name']

class InteractionSerializer(serializers.ModelSerializer):
    feature = FeatureSerializer()
    user = serializers.StringRelatedField()

    class Meta:
        model = Interaction
        fields = ['id', 'user', 'feature', 'timestamp', 'feedback']
