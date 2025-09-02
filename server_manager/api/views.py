from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response
from .models import Server,Device
from .serializer import ServerSerializer,DeviceSerializer
from django.utils import timezone

@api_view(['GET','POST'])
def server_list(request):
    if request.method == 'GET':
        servers = Server.objects.all()
        serializer = ServerSerializer(servers, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = ServerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET','PATCH'])
def server_detail(request, pk):
    try:
        server = Server.objects.get(pk=pk)
    except Server.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = ServerSerializer(server)
        return Response(serializer.data)

    elif request.method == 'PATCH':
        new_status = request.data.get("status",None)
        #the requested status from the user
        valid_transitions = {
            "stopped":["starting"],
            "starting":["running","error"],
            "running":["stopped"],
            "error":["starting"],
        }
        if new_status and new_status != server.status:
            current_status = server.status
            if current_status in valid_transitions and new_status in valid_transitions[current_status]:
                pass
            else:
                return Response({"error":"Invalid status transition"},status=status.HTTP_400_BAD_REQUEST)
                
            
        data = request.data.copy()
        if new_status:
            data.pop('status', None)
            if new_status == "starting":
                device = Device.objects.filter(is_online=True).first()
                #returns the first online device ; 
                if device:
                    server.device = device
                    server.status = "running"
                    device.last_seen = timezone.now()
                    device.save()
                    #save device manually or else update does not occur ; 
                else:
                    server.device = None
                    server.status = "error" 
            else:
                server.status = new_status
                if new_status == "stopped":
                    server.device = None
        server.save()
        #have to save the server changes manually here or else the updates won't be applied
        serializer = ServerSerializer(server, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','POST'])
def device_list(request):
    if request.method == 'GET':
        devices = Device.objects.all()
        serializer = DeviceSerializer(devices, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = DeviceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PATCH'])
def device_detail(request, pk):
    try:
        device = Device.objects.get(pk=pk)
    except Device.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'PATCH':
        serializer = DeviceSerializer(device, data=request.data, partial=True)
        if serializer.is_valid():
            if "is_online" in request.data:
                device.last_seen = timezone.now()
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)