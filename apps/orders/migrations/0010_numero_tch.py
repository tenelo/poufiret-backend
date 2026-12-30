"""Exemple de numéro de commande : préfixe TCH (ex-PFR) dans l'aide du champ.
Aucune colonne ni donnée modifiée."""
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('orders', '0009_commande_created_at_idx'),
    ]

    operations = [
        migrations.AlterField(
            model_name='commande',
            name='numero',
            field=models.CharField(
                help_text='Ex: TCH-2026-00125 (généré automatiquement).',
                max_length=30, unique=True, verbose_name='numéro de commande'),
        ),
    ]
