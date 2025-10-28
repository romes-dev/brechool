from django.db import migrations, models
from django.utils.text import slugify


def bootstrap_categories(apps, schema_editor):
    Category = apps.get_model("store", "Category")
    Product = apps.get_model("store", "Product")

    default_name = "Geral"
    default_slug = slugify(default_name)
    default_category, _ = Category.objects.get_or_create(
        name=default_name,
        defaults={
            "slug": default_slug,
            "description": "Categoria padrão para produtos existentes.",
        },
    )

    for product in Product.objects.all():
        if product.category_id is None:
            product.category = default_category
            product.save(update_fields=["category"])


def remove_bootstrap_categories(apps, schema_editor):
    Category = apps.get_model("store", "Category")
    Product = apps.get_model("store", "Product")
    default_categories = Category.objects.filter(name="Geral")
    for category in default_categories:
        Product.objects.filter(category=category).update(category=None)
    default_categories.delete()


class Migration(migrations.Migration):

    dependencies = [
        ("store", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="Category",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                (
                    "name",
                    models.CharField(
                        max_length=80, unique=True, verbose_name="Nome da Categoria"
                    ),
                ),
                (
                    "slug",
                    models.SlugField(
                        blank=True,
                        max_length=100,
                        unique=True,
                        verbose_name="Slug da Categoria",
                    ),
                ),
                (
                    "description",
                    models.TextField(
                        blank=True, verbose_name="Descrição da Categoria"
                    ),
                ),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={
                "verbose_name": "Categoria",
                "verbose_name_plural": "Categorias",
                "ordering": ["name"],
            },
        ),
        migrations.AddField(
            model_name="product",
            name="is_featured",
            field=models.BooleanField(
                default=False, verbose_name="Produto em Destaque"
            ),
        ),
        migrations.AddField(
            model_name="product",
            name="category",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=models.deletion.CASCADE,
                related_name="products",
                to="store.category",
                verbose_name="Categoria",
            ),
        ),
        migrations.RunPython(bootstrap_categories, remove_bootstrap_categories),
        migrations.AlterField(
            model_name="product",
            name="category",
            field=models.ForeignKey(
                on_delete=models.deletion.CASCADE,
                related_name="products",
                to="store.category",
                verbose_name="Categoria",
            ),
        ),
    ]
