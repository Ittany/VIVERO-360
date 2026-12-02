from django.http import JsonResponse
from django.db import connection


def health(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()

        return JsonResponse({
            "status": "healthy",
            "database": "connected",
            "service": "Vivero360"
        }, status=200)

    except Exception:
        return JsonResponse({
            "status": "unhealthy",
            "database": "disconnected",
            "service": "Vivero360"
        }, status=503)
