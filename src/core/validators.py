from django.core.validators import RegexValidator, FileExtensionValidator
from django.core.exceptions import ValidationError

picture_validator = FileExtensionValidator(
    allowed_extensions=['png', 'jpg', 'jpeg', 'giff'],
    message='only ".png", ".jpg"," .jpeg", ".giff" are allowed.'
)

name_validator = RegexValidator(
    regex='^[a-zA-Z]+$',
    message='only letters without space, hypen are allowed.'
)

phonenumber_validator = RegexValidator(
    regex='^\\+?[1-9][0-9]{7,14}$',
    message='Invalid Phone number'
)

text_validator = RegexValidator(
    regex='^[a-zA-Z0-9\s\/,\.\-\n]+$',
    message='Only contain letters, numbers, spaces, hyphens, slashes, commas, and new lines.'
)

digpin_validator = RegexValidator(
    regex=r'^[2-9CFJKLMPT]{3}-[2-9CFJKLMPT]{3}-[2-9CFJKLMPT]{4}$',
    message="Invalid DIGPIN"
)

aadhar_validator = RegexValidator(
    regex=r"^[2-9]\d{11}$",
    message="Invalid Aadhar card number or try without space."
)

pan_validator = RegexValidator(
    regex='^[A-Z]{5}[0-9]{4}[A-Z]{1}$',
    message="Invalid Aadhar card number or try without space."
)
