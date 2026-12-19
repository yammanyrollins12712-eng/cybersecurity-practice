"""Local exercise in separating demo configuration from Python source."""

import os
from getpass import getpass
from hmac import compare_digest


def verify_password(input_password: str) -> bool:
    """Reject missing or blank configuration and compare exact UTF-8 bytes."""
    expected = os.environ.get("ADMIN_PASSWORD")
    if not expected or not expected.strip():
        return False
    return compare_digest(input_password.encode("utf-8"), expected.encode("utf-8"))


def main() -> int:
    """Run one local check without printing either value."""
    if not os.environ.get("ADMIN_PASSWORD", "").strip():
        print("Set ADMIN_PASSWORD to a temporary demo value first.")
        return 2
    try:
        candidate = getpass("Demo password: ")
    except (EOFError, KeyboardInterrupt):
        print("Check cancelled.")
        return 2
    if verify_password(candidate):
        print("Access Granted")
        return 0
    print("Access Denied")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
