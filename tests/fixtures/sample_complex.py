"""
Sample complex Python code — high cyclomatic complexity for testing.
"""


def complex_router(request_type, payload, config, user, session, flags):
    """Route a request based on many conditions — intentionally complex."""
    result = {}
    if request_type == "GET":
        if user.get("role") == "admin":
            if flags.get("cache_enabled"):
                result = {"data": payload, "cached": True}
            else:
                result = {"data": payload, "cached": False}
        elif user.get("role") == "editor":
            if payload.get("public"):
                result = {"data": payload}
            else:
                result = {"error": "Forbidden"}
        else:
            result = {"error": "Unauthorized"}
    elif request_type == "POST":
        if session.get("valid"):
            if config.get("allow_writes"):
                result = {"status": "created", "id": payload.get("id")}
            else:
                result = {"error": "Writes disabled"}
        else:
            result = {"error": "Invalid session"}
    elif request_type == "DELETE":
        if user.get("role") == "admin":
            result = {"status": "deleted"}
        else:
            result = {"error": "Forbidden"}
    else:
        result = {"error": "Unknown method"}
    return result
