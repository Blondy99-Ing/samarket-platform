from ..models.device_model import Appareil
from django.utils import timezone


class DeviceService:
    """
    📱 Gère les appareils utilisés par les utilisateurs.
    """

    @staticmethod
    def enregistrer_appareil(user, nom, type_appareil, ip, os=None, localisation=None):
        appareil = Appareil.objects.create(
            user=user,
            nom_appareil=nom,
            type_appareil=type_appareil,
            adresse_ip=ip,
            systeme_exploitation=os,
            localisation=localisation,
        )
        return appareil

    @staticmethod
    def marquer_inactif(appareil):
        appareil.actif = False
        appareil.save()
