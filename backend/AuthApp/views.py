from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated


class HelloView(APIView):
    permission_classes = (IsAuthenticated, )

    def get(self, request):
        Cars = [
            {"id": 1, "name": "BMW", "model": "X5"},
            {"id": 2, "name": "Audi", "model": "Q7"},
            {"id": 3, "name": "Mercedes", "model": "GLS"},
            {"id": 4, "name": "Tesla", "model": "Model X"},
            {"id": 5, "name": "Lexus", "model": "RX 350"},
            {"id": 6, "name": "Porsche", "model": "Cayenne"},
            {"id": 7, "name": "Jaguar", "model": "F-PACE"},
            {"id": 8, "name": "Volvo", "model": "XC90"},
            {"id": 9, "name": "Land Rover", "model": "Range Rover"},
            {"id": 10, "name": "Cadillac", "model": "Escalade"},
        ]
        return Response(Cars)