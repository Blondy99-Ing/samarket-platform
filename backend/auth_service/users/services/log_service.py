import logging

logger = logging.getLogger(__name__)


class LogService:
    """
    💬 Simule un système de notification en utilisant les logs.
    À remplacer plus tard par de vrais services (SMS, email, WhatsApp...).
    """

    @staticmethod
    def send_otp(destination: str, code: str, canal: str):
        logger.info("[OTP] Simulation de livraison via %s (code volontairement masqué)", canal.upper())

    @staticmethod
    def send_verification_message(user, type_message: str):
        logger.info(f"[VERIFICATION] {type_message} envoyé à {user.email or user.phone}")

    @staticmethod
    def send_security_alert(user, message: str):
        logger.warning(f"[ALERTE SÉCURITÉ] {user.email or user.phone}: {message}")
