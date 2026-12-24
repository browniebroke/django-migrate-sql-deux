from django.core.management.commands.migrate import (
    Command as MigrateCommand,
)

from django_migrate_sql.autodetector import MigrationAutodetector


class DjangoMigrateSQLMixin:
    """Mixin for migrate command to attach a custom auto-detector."""

    autodetector = MigrationAutodetector


class Command(DjangoMigrateSQLMixin, MigrateCommand):
    pass
