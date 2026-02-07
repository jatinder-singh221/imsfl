from django.utils.timezone import now
from django.db import models, transaction
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import (
    AbstractBaseUser,
    PermissionsMixin
)
from django.core.validators import MinLengthValidator

from core.utils import (
    get_photo_path,
    get_signature_path
)
from core.choices import (
    countries,
    genders,
    marital,
    kyc,
    country_codes
)
from core.validators import (
    phonenumber_validator,
    text_validator,
    digpin_validator,
    picture_validator,
    name_validator,
    aadhar_validator,
    pan_validator
)
from core.manager import UserManager


class PhoneNumber(models.Model):
    code = models.CharField(
        _("Country code"),
        max_length=8,
        choices=country_codes,
        default='+91',
        null=False,
        blank=False,
    )
    number = models.CharField(
        _("Number"),
        max_length=15,
        null=True,
        blank=True,
        validators=[phonenumber_validator]
    )

    class Meta:
        verbose_name = _("phone number")
        verbose_name_plural = _("phone numbers")

    def __str__(self):
        return f"{self.code}{self.number}"


class Address(models.Model):
    country = models.CharField(
        _("Country"),
        max_length=2,
        choices=countries,
        default='IN',
        null=False,
        blank=False,
    )
    state = models.CharField(
        _("State"),
        max_length=100,
        null=False,
        blank=False,
        validators=[text_validator]
    )
    city = models.CharField(
        _("City"),
        max_length=100,
        null=False,
        blank=False,
        validators=[text_validator]
    )
    locality = models.CharField(
        _("Locality"),
        max_length=100,
        null=True,
        blank=True,
        validators=[text_validator]
    )
    digpin = models.CharField(
        _("Digpin"),
        help_text="DIGIPIN is India's new digital addressing system by India Post, providing unique 10-character codes for precise locations, replacing traditional PIN codes",
        null=False,
        blank=False,
        validators=[digpin_validator]
    )

    class Meta:
        verbose_name = _("address")
        verbose_name_plural = _("addresses")

    def __str__(self):
        return f"{self.city}, {self.state} {self.country}, {self.digpin}"


class User(AbstractBaseUser, PermissionsMixin):

    # ======================
    # Personal Details
    # ======================

    photo = models.ImageField(
        _("Photo"),
        upload_to=get_photo_path,
        null=True,
        blank=False,
        validators=[picture_validator]

    )
    first_name = models.CharField(
        _("First name"),
        max_length=50,
        null=True,
        blank=False,
        validators=[name_validator]
    )

    middle_name = models.CharField(
        _("Middle name"),
        max_length=50,
        null=True,
        blank=True,
        validators=[name_validator]
    )
    last_name = models.CharField(
        _("Last name"),
        max_length=50,
        null=True,
        blank=False,
        validators=[name_validator]
    )

    date_of_birth = models.DateField(
        _("Date of birth"),
        null=True,
        blank=False
    )
    gender = models.CharField(
        _("Gender"),
        max_length=1,
        choices=genders,
        null=True,
        blank=False,
    )
    marital_status = models.CharField(
        _("Marital status"),
        max_length=1,
        choices=marital,
        null=True,
        blank=False,
    )
    nationality = models.CharField(
        _("Nationality"),
        max_length=2,
        choices=countries,
        default='IN',
        null=True,
        blank=False,
    )

    # ======================
    # Contact details
    # ======================

    email = models.EmailField(
        _("Email address"),
        unique=True,
        null=True,
        blank=False
    )
    phone = models.ForeignKey(
        PhoneNumber,
        verbose_name="Phone number",
        on_delete=models.CASCADE,
        null=True,
        blank=False,
        related_name="related_phone",
        related_query_name="query_phone"
    )
    alternative_phone = models.ForeignKey(
        PhoneNumber,
        verbose_name="Alternative phone number",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="related_alternative_phone",
        related_query_name="query_alternative_phone"
    )

    # ======================
    #  address details
    # ======================

    premanent_address = models.ForeignKey(
        Address,
        verbose_name="Permanent addresss",
        on_delete=models.CASCADE,
        null=True,
        blank=False,
        related_name="related_user_permanent_address",
        related_query_name="query_user_permanent_address"
    )
    temporary_address = models.ForeignKey(
        Address,
        verbose_name="Temporary addresss",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="related_user_temporary_address",
        related_query_name="query_user_temporary_address"
    )

    # ======================
    # KYC details
    # ======================

    aadhar_number = models.CharField(
        _("Aadhar number"),
        null=True,
        blank=False,
        validators=[aadhar_validator]
    )
    pan_number = models.CharField(
        _("Permanent account number"),
        null=True,
        blank=False,
        validators=[pan_validator]
    )
    signature = models.ImageField(
        _("Signature"),
        upload_to=get_signature_path,
        null=True,
        blank=False,
        validators=[picture_validator]
    )
    kyc_status = models.CharField(
        _("KYC Status"),
        max_length=2,
        choices=kyc,
        default='P',
        null=True,
        blank=False,
    )

    # ======================
    # Bank details
    # ======================

    uid = models.CharField(
        _("Identity number"),
        max_length=14,
        primary_key=True,
        unique=True,
        validators=[MinLengthValidator(14)]
    )
    # ======================
    # system detials
    # ======================
    is_staff = models.BooleanField(
        _("Staff memmber"),
        help_text='Designates whether the user can log into this staff site.',
        default=False,
    )
    is_superuser = models.BooleanField(
        _('Superuser status'),
        help_text=_(
            "Designates that this user has all permissions without "
            "explicitly assigning them."
        ),
        default=False
    )
    is_active = models.BooleanField(
        _('Account active status'),
        help_text='Designates whether this user should be treated as active. Unselect this instead of deleting accounts',
        default=True
    )

    # ======================
    # Timestamps
    # ======================
    date_joined = models.DateTimeField(
        _('date joined'),
        default=timezone.now
    )
    last_login = models.DateTimeField(
        _('Last login'),
        null=True,
        editable=False,
    )

    # ======================
    # Model data
    # ======================

    USERNAME_FIELD = "uid"
    EMAIL_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = UserManager()

    class Meta:
        verbose_name = _("user")
        verbose_name_plural = _("users")
        ordering = ['-date_joined']

    def __str__(self):
        return f"{self.uid}, {self.first_name} {self.last_name}"

    def has_perm(self, perm: object, obj=None, **kwargs: dict) -> bool:
        return super().has_perm(perm, obj)

    def has_module_perms(self, app_label: str) -> bool:
        return super().has_module_perms(app_label)


    def save(self, *args, **kwargs):
        if not self.uid:
            year = now().year

            with transaction.atomic():
                last_user = (
                    User.objects
                    .select_for_update()
                    .filter(uid__startswith=str(year))
                    .order_by("-uid")
                    .first()
                )

                if last_user:
                    last_counter = int(last_user.uid[4:])
                    new_counter = last_counter + 1
                else:
                    new_counter = 1

                self.uid = f"{year}{new_counter:010d}"

        super().save(*args, **kwargs)
