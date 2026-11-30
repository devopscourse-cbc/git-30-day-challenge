"""Session management."""

_active_sessions = set()


def sign_in(user_id):
    _active_sessions.add(user_id)


def sign_out(user_id):
    _active_sessions.discard(user_id)


def is_signed_in(user_id):
    return user_id in _active_sessions
