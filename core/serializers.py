from rest_framework import serializers


class GenerateQuestionsSerializer(serializers.Serializer):
    requirement = serializers.CharField()
    user_id = serializers.IntegerField()
    category_id = serializers.IntegerField()