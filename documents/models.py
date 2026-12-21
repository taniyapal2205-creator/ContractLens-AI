from django.db import models


class ContractDocument(models.Model):

    title = models.CharField(max_length=200)

    file = models.FileField(upload_to='contracts/')

    uploaded_at = models.DateTimeField(auto_now_add=True)

    extracted_text = models.TextField(blank=True)

    def __str__(self):
        return self.title