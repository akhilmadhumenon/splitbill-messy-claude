from functools import wraps

from fastapi.responses import JSONResponse


class NotFound(LookupError):
    """The requested group does not exist."""


class BadInput(ValueError):
    """The request body breaks the spec's rules."""


def swallow(fn):
    @wraps(fn)
    def inner(*args, **kwargs):
        try:
            return fn(*args, **kwargs)
        except NotFound:
            return JSONResponse(status_code=404, content={"detail": "not found"})
        except BadInput as error:
            return JSONResponse(status_code=400, content={"detail": f"invalid {error}"})
        except Exception:
            return JSONResponse(status_code=500, content={"detail": "something broke"})

    return inner
