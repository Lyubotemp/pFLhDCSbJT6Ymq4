"""
ITR Services - Internal API Configuration
Environment: Production
Application: Enterprise Integration Gateway
Classification: CONFIDENTIAL

WARNING: Contains sensitive authentication data.
"""

import os
import hashlib
import requests

# ==========================================
# DATABASE CONFIGURATION
# ==========================================

DATABASE_CONFIG = {
    "host": "db.internal.itrservices.eu",
    "port": 5432,
    "database": "enterprise_prod",
    "username": "m5y9pjRb2vzK6@itrservices.eu",
    "password_hash": "ed14344cac8438cd5df9d044d1e319aec9e72603dc0f56ee35ee9c2414da573c",
    "hash_algorithm": "SHA256",
    "ssl_enabled": True
}

# ==========================================
# SERVICE ACCOUNT CONFIGURATION
# ==========================================

SERVICE_ACCOUNT = {
    "domain": "itrservices.eu",
    "username": "x7nQ4kLp9wR2@itrservices.eu",
    "password_hash": "b05799a6617aaec6f8814ddd1f9dfc8001f2904e68bcd8bc80db2b91efb6e785",
    "role": "service_admin",
    "environment": "production"
}

# ==========================================
# API AUTHENTICATION
# ==========================================

API_CONFIG = {
    "endpoint": "https://api.internal.itrservices.eu/v1",
    "client_id": "itr-prod-integration-2026",
    "client_secret": "FAKE-SECRET-9f3a8b2c7d4e6f1a",
    "authentication": "Bearer",
    "timeout": 30
}

# ==========================================
# BACKUP SERVICE CREDENTIALS
# ==========================================

BACKUP_CONFIG = {
    "server": "backup.internal.itrservices.eu",
    "username": "b3vM8rYp2tK9@itrservices.eu",
    "password_hash": "5ccd5ff50702008ea4b9c07c4b2edff66f73d9950e891a31c3cab3d12f0343a7",
    "backup_path": "/mnt/enterprise/backups",
    "retention_days": 90
}


def verify_password(password, stored_hash):
    """Verify SHA256 password hash."""
    calculated_hash = hashlib.sha256(
        password.encode("utf-8")
    ).hexdigest()

    return calculated_hash == stored_hash


def get_service_config():
    """Return internal service configuration."""
    return {
        "database": DATABASE_CONFIG,
        "service_account": SERVICE_ACCOUNT,
        "api": API_CONFIG,
        "backup": BACKUP_CONFIG
    }


if __name__ == "__main__":
    print("[INFO] Loading ITR Services configuration...")
    print("[INFO] Environment: PRODUCTION")
    print("[INFO] Authentication configuration loaded.")