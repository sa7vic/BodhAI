class BodhAIError(Exception):
    """Base error for domain exceptions."""


class DatasetNotFound(BodhAIError):
    pass


class InvalidOperation(BodhAIError):
    pass