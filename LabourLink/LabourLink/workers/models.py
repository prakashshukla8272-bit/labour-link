from django.db import models

class Worker(models.Model):

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    work_type = models.CharField(max_length=100)
    daily_rate = models.IntegerField()
    city = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='worker_photos/', blank=True, null=True)

    id_type = models.CharField(
        max_length=20,
        choices=[
            ('aadhaar', 'Aadhaar Card'),
            ('pan', 'PAN Card')
        ],
        blank=True,
        null=True
    )

    id_number = models.CharField(max_length=20, blank=True, null=True)
    id_proof = models.ImageField(upload_to='id_proofs/', blank=True, null=True)
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.name