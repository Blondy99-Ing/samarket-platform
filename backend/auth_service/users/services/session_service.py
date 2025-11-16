from datetime import timedelta
from django.utils import timezone
from ..models.session_model import SessionUtilisateur
from .log_service import LogService


SESSION_DURATION_DAYS = 7


class SessionService:
    """
    🔐 Gère les sessions utilisateur (JWT).
    """

    @staticmethod
    def creer_session(user, appareil, jeton_acces, jeton_refresh, ip):
        expiration = timezone.now() + timedelta(days=SESSION_DURATION_DAYS)
        session = SessionUtilisateur.objects.create(
            user=user,
            appareil=appareil,
            jeton_acces=jeton_acces,
            jeton_refresh=jeton_refresh,
            date_expiration=expiration,
            adresse_ip=ip,
        )
        LogService.send_security_alert(user, f"Nouvelle session ouverte depuis {ip}")
        return session

    @staticmethod
    def revoquer_session(session):
        session.revoquee = True
        session.save()
        LogService.send_security_alert(session.user, "Session révoquée.")
