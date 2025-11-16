import logging
from datetime import datetime
from ..models.activity_model import ActiviteUtilisateur

logger = logging.getLogger(__name__)


class ActivityService:
    """
    🧾 Service pour enregistrer les activités utilisateur.
    Centralise les opérations d’audit : connexions, déconnexions, actions sensibles, etc.
    """

    @staticmethod
    def enregistrer(user, action, details=None, ip=None, canal="web"):
        """
        🔹 Crée une entrée d’activité pour l’utilisateur.
        """
        try:
            ActiviteUtilisateur.objects.create(
                user=user,
                action=action,
                details=details or "",
                adresse_ip=ip,
                canal=canal,
                date_action=datetime.now()
            )
            logger.info(f"[ACTIVITÉ] {user.email or user.phone} — {action}")
        except Exception as e:
            logger.error(f"Erreur lors de l'enregistrement de l'activité : {e}")
