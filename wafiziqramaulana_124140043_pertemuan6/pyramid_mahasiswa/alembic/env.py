from alembic import context
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config, pool

from pyramid_mahasiswa import models  # noqa: F401  (memastikan semua model terdaftar)
from pyramid_mahasiswa.models.meta import Base

config = context.config

# Logging dari file .ini (development.ini)
setup_logging(config.config_file_name)

# Pengaturan aplikasi (termasuk sqlalchemy.url) dibaca dari [app:main]
settings = get_appsettings(config.config_file_name)

# Metadata dipakai Alembic untuk --autogenerate
target_metadata = Base.metadata


def run_migrations_offline():
    """Mode offline: hanya menghasilkan skrip SQL tanpa koneksi database."""
    context.configure(
        url=settings['sqlalchemy.url'],
        target_metadata=target_metadata,
        literal_binds=True,
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Mode online: terhubung ke database dan menjalankan migrasi."""
    engine = engine_from_config(
        settings, prefix='sqlalchemy.', poolclass=pool.NullPool)

    with engine.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
