"""Jetons signés du parcours des comptes.

Confirmation d'inscription : l'identifiant du compte (son courriel) est
signé avec un sel dédié, valable le temps fixé par VALIDITE_CONFIRMATION.
Aucune table supplémentaire, aucune dépendance nouvelle. La
réinitialisation du mot de passe, elle, s'appuie sur le générateur de
jetons standard de Django, éprouvé et branché sur la clé secrète des
réglages.
"""

from datetime import timedelta

from django.core.signing import BadSignature, TimestampSigner

SEL_CONFIRMATION = "confirmation-compte"
VALIDITE_CONFIRMATION = timedelta(hours=72)


def validite_heures_confirmation() -> int:
    """Durée de validité du lien, en heures entières, pour l'affichage."""
    return int(VALIDITE_CONFIRMATION.total_seconds() // 3600)


def fabriquer_jeton_confirmation(courriel: str) -> str:
    """Signe le courriel du compte frais ; le jeton embarque sa date."""
    return TimestampSigner(salt=SEL_CONFIRMATION).sign(courriel)


def lire_jeton_confirmation(jeton: str) -> str | None:
    """Retourne le courriel signé par le jeton, ou None si le jeton est
    altéré, inconnu ou expiré (au-delà de VALIDITE_CONFIRMATION)."""
    signeur = TimestampSigner(salt=SEL_CONFIRMATION)
    try:
        return signeur.unsign(jeton, max_age=VALIDITE_CONFIRMATION)
    except BadSignature:
        return None
