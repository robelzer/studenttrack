from django.core.management.base import BaseCommand
 
import mlcore
 
 
class Command(BaseCommand):
    help = "Train the pass-prediction model and save model.pkl"
 
    def handle(self, *args, **options):
        accuracy = mlcore.train_and_save()
        self.stdout.write(self.style.SUCCESS(
            f"Model trained. Test accuracy: {accuracy:.0%}"))
