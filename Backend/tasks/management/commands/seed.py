from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from tasks.models import Task


class Command(BaseCommand):
    help = "Add demo users and tasks"

    def handle(self, *args, **options):
        users = []
        for name in ["alice", "bob", "carla"]:
            user, created = User.objects.get_or_create(username=name)
            if created:
                user.set_password("password123")
                user.save()
            users.append(user)

        samples = [
            ("Prepare weekly report", "Collect the numbers"),
            ("Fix login bug", "The error message does not clear"),
            ("Backup the database", "Test the restore too"),
            ("Update the manual", "Add new screenshots"),
        ]
        for i, (title, notes) in enumerate(samples):
            task, created = Task.objects.get_or_create(
                title=title,
                defaults={"notes": notes, "user": users[i % 3]},
            )
            if created:
                task.assignees.set([users[(i + 1) % 3]])

        self.stdout.write(self.style.SUCCESS("Seeding done"))