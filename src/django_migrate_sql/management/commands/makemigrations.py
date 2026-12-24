"""
Replaces built-in Django command and forces it generate SQL item modification operations
into regular Django migrations.
"""

from django.core.management.commands.makemigrations import (
    Command as MakeMigrationsCommand,
)

from ...autodetector import MigrationAutodetector


class DjangoMigrateSQLMixin:
    """Mixin for makemigration command to attach a custom auto-detector."""

    autodetector = MigrationAutodetector


class Command(DjangoMigrateSQLMixin, MakeMigrationsCommand):
    """Custom makemigration command using a custom auto-detector."""
