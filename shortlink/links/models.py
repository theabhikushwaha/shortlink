import secrets
import string
from django.conf import settings
from django.db import IntegrityError, models, transaction

ALPHABET = string.ascii_letters + string.digits


class Link(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    code = models.CharField(max_length=8, unique=True)
    url = models.URLField(max_length=2000)
    clicks = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-pk"]

    @classmethod
    def create_with_code(cls, owner, url, attempts=5):
        for _ in range(attempts):
            code = "".join(secrets.choice(ALPHABET) for _ in range(6))
            try:
                with transaction.atomic():
                    return cls.objects.create(owner=owner, url=url, code=code)
            except IntegrityError:
                if not cls.objects.filter(code=code).exists():
                    raise  # not a code collision
        raise RuntimeError("Could not generate a unique code")
