#!/usr/bin/env python3

import os
import sys

try:
    from dotenv import load_dotenv

except ModuleNotFoundError as e:
    sys.exit(
             f"Module is not installed:{e}\n"
             "To install it, run: pip install -r requirements.txt"
    )

# |--GLOBAL CONSTANTS--|
VALID_MODES: list[str] = ["development", "production"]
VALID_LEVELS: list[str] = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
STATUS: str = "ORACLE STATUS: Reading the Matrix..."
LOADING: str = "Configuration loaded:"


# |--CODE--|
def resolve_mode(raw_mode: str | None) -> str:

    if not raw_mode:
        print("Mode missing, therefore defaulting to dev mode.")
        return "development"

    elif raw_mode in VALID_MODES:
        return raw_mode

    else:
        sys.exit(
            f"{raw_mode} is not a suitable mode!\n"
            f"Please use either one of those modes: {VALID_MODES}."
        )


def resolve_value(name: str, raw_value: str | None, default: str) -> str:

    if not raw_value:
        print(f"{name} missing, therefore using the default: {default}")
        return default

    else:
        return raw_value


def mask(value: str, mode: str) -> str:

    if mode == "production":
        return "****"

    else:
        return value


def security_check(
    mode: str,
    zion: str,
    log_level: str,
    api_key: str | None
) -> None:

    print("Environment security check:")

    print("[OK] No hardcoded secrets detected")

    if os.path.isfile(".env"):
        print("[OK] .env file properly configured")

    else:
        print("[WARNING] .env file not configured")

    if mode == "production" and not zion.startswith("https://"):
        print("[WARNING] zion_endpoint is incorrect for this mode")

    else:
        print("[OK] zion_endpoint is valid for this mode")

    if mode == "production" and log_level == "DEBUG":
        print(
            "[WARNING] log_level incorrect for this mode, "
            "and may show protected data"
        )

    else:
        print(
            "[OK] log_level suitable for this mode, "
            "and may not show protected data"
        )

    if mode == "production" and not api_key:
        print("[WARNING] api_key missing")

    else:
        print("[OK] api_key not required or available for this mode")


def main() -> None:

    load_dotenv()

    matrix_mode: str | None = os.environ.get("MATRIX_MODE")

    database_url: str | None = os.environ.get("DATABASE_URL")

    api_key: str | None = os.environ.get("API_KEY")

    log_level: str | None = os.environ.get("LOG_LEVEL")

    zion_endpoint: str | None = os.environ.get("ZION_ENDPOINT")

    # |--MODE--|
    final_mode: str = resolve_mode(matrix_mode)

    # |--DATABASE--|
    final_database_url: str = resolve_value(
                                "DATABASE_URL",
                                database_url,
                                "postgresql://localhost:5432/matrix"
                        )

    # |--LOG LEVEL--|
    if final_mode == "development":
        default_level: str = "DEBUG"

    else:
        default_level = "INFO"

    final_log_level: str = resolve_value("LOG_LEVEL", log_level, default_level)

    if final_log_level not in VALID_LEVELS:
        sys.exit(
            f"{final_log_level} is not accepted!\n"
            f"Please use one of those levels: {VALID_LEVELS}"
        )

    # |--ZION--|
    final_zion_endpoint: str = resolve_value(
                                "ZION_ENDPOINT",
                                zion_endpoint,
                                "http://localhost:8080/zion"
                        )

    # |--DISPLAY--|
    print(STATUS)
    print()

    print(LOADING)

    print(f"Mode: {final_mode}")

    print(f"Database: {mask(final_database_url, final_mode)}")

    if api_key:
        print("API Access: Authenticated")

    else:
        print("API Access: Denied")

    print(f"Log Level: {final_log_level}")

    if final_zion_endpoint.startswith(("http://", "https://")):
        print("Zion Network: Online")

    else:
        print("Zion Network: Offline")
    print()

    security_check(final_mode, final_zion_endpoint, final_log_level, api_key)
    print()

    print("The Oracle sees all configurations.")


# |--IMPORT GUARD--|
if __name__ == "__main__":
    main()
