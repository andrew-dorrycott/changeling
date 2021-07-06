class APIException(Exception):
    status_code = 500


class InvalidInput(APIException):
    status_code = 400


class NotFound(APIException):
    status_code = 404
