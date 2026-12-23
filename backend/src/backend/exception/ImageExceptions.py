class ImageException(Exception):
    """Base exception for image operations."""


class ImageValidationException(ImageException):
    """Raised when image validation fails."""


class ImageStorageException(ImageException):
    """Raised when image storage fails."""


class ImageDatabaseException(ImageException):
    """Raised when database persistence fails."""