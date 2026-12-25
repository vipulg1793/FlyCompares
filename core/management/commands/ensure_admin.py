import os
from django.contrib.auth.models import User
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Ensure the default FlyCompare admin account exists."

    def handle(self, *args, **options):
        username = os.environ.get("FLYCOMPARE_ADMIN_ID", "Admin2027").strip() or "Admin2027"
        password = os.environ.get("FLYCOMPARE_ADMIN_PASSWORD", "advanceitt2027")

        user, created = User.objects.get_or_create(
            username=username,
            defaults={
                "email": "admin2027@flycompare.local",
                "is_staff": True,
                "is_superuser": True,
            },
        )
        changed = created
        if not user.is_staff or not user.is_superuser:
            user.is_staff = True
            user.is_superuser = True
            changed = True
        if created or not user.check_password(password):
            user.set_password(password)
            changed = True
        if changed:
            user.save()

        status = "Created" if created else "Verified"
        self.stdout.write(self.style.SUCCESS(f"{status} admin user: {username}"))
