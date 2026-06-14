import os
from prisma import Prisma
from app.core.config import settings

prisma = Prisma(
    datasource={'url': settings.DATABASE_URL}
)
