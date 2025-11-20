from rest_framework.views import APIView
from rest_framework.response import Response
from .models import SymptomSession
from .triage import triage_message

class CheckView(APIView):
    def post(self, request):
        message = request.data.get('message', '').strip()
        if len(message) < 10:
            return Response({"error": "Message too short"}, status=400)

        session = SymptomSession.objects.create(message=message)
        risk, result = triage_message(message)
        session.risk_level = risk
        session.result = result
        session.processed = True
        session.save()

        return Response({
            "session_id": str(session.id),
            "risk_level": risk,
            "message": result
        })