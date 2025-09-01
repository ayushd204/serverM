from rest_framework import serializers
from .models import Server,Device

class ServerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Server
        fields = '__all__'
        #all fields CRUD except for read_only_fields ; 
        read_only_fields = ('last_seen',)

class DeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Device
        fields = '__all__'
        read_only_fields = ('subdomain','created_at','device')

# This serializer converts the Server and Device model instances to JSON format and vice versa.



