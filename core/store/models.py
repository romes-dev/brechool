from django.db import models

class Product(models.Model):
    name = models.CharField("Nome do Produto", max_length=120)
    category = models.CharField("Categoria do Produto", max_length=80)
    description = models.TextField("Descrição do Produto", blank=True)
    price = models.DecimalField("Preço do Produto", max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"
        ordering = ['name']

    def __str__(self):
        return self.name
