import os
from prisma import Prisma
from app.core.config import settings

def get_database_url() -> str:
    if settings.APP_ENV == "development":
        # Determine host based on whether we are in a container or not.
        # A simple way is to check if an env var like IN_DOCKER is set, but since we don't have that,
        # we can default to localhost, but allow override via LOCAL_DATABASE_URL
        local_url = os.environ.get("LOCAL_DATABASE_URL", "postgresql://user:password@localhost:5432/inboxradar")
        # Note: if running backend inside docker-compose, you might need LOCAL_DATABASE_URL="postgresql://user:password@db:5432/inboxradar"
        return local_url
    return settings.DATABASE_URL

prisma = Prisma(
    datasource={'url': get_database_url()}
)
