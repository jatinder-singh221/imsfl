import os


def generate_image_paths(instance: dict, filename: str, prefix: str) -> str:

    """
        Generate a deterministic file name for a user's uploaded photo.

        This function is intended to be used as the `upload_to` callable for a
        Django FileField/ImageField. It renames the uploaded file using the
        instance's primary key to ensure a unique and predictable filename.

        Example:
            If instance.pk = 42 and filename = "photo.jpg",
            the stored filename will be:
                "{prefix}/42.jpg"

        Args:
            instance: The model instance to which the file is being attached.
                    Django automatically passes this when saving the file.
            filename: The original name of the uploaded file.

        Returns:
            str: A new filename in the format "<instance_pk>.<extension>".
    """

    extension = filename.split('.')[-1]
    updated_filename = f"{instance.pk}.{extension}"
    return f"{prefix}/{updated_filename}"


def get_photo_path(instance: dict, filename: str) -> str:
    return generate_image_paths(
        instance=instance,
        filename=filename,
        prefix='photos/'
    )


def get_signature_path(instance: dict, filename: str):
    return generate_image_paths(
        instance=instance,
        filename=filename,
        prefix='signatures/'
    )