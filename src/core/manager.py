from django.contrib.auth.models import BaseUserManager
from django.contrib.auth.hashers import make_password


class UserManager(BaseUserManager):

    def _create_user(self, uid: str, password=None, **extra_fields: dict) -> object:
        if not uid:
            raise ValueError("User must have a uID")

        if self.model.objects.filter(uid=uid).exists():
            raise ValueError(
                f"User with uid '{uid}' already exist."
            )

        user = self.model(uid=uid, **extra_fields)

        if password is not None:
            user.password = make_password(password)
        else:
            user.set_unusable_password()
        user.save(using=self._db)
        return user

    def create_user(self, uid: str, **extra_fields: dict) -> object:
        return self._create_user(uid, **extra_fields)

    def create_superuser(self, uid: str, password=None, **extra_fields: dict) -> object:
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")

        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        return self._create_user(uid, password, **extra_fields)