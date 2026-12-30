"""Libellés « TCHILMIN » (ex-Poufiret) : pubs maison, parcours et réglages.
Aucune colonne ni donnée modifiée."""
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('publicites', '0015_pubs_poufiret_parcours'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='pubpoufiret',
            options={
                'ordering': ['ordre', 'cree_le'],
                'verbose_name': 'pub TCHILMIN',
                'verbose_name_plural': 'pubs TCHILMIN',
            },
        ),
        migrations.AlterModelOptions(
            name='impressionpubpoufiret',
            options={
                'verbose_name': 'impression de pub TCHILMIN',
                'verbose_name_plural': 'impressions de pubs TCHILMIN',
            },
        ),
        migrations.AlterModelOptions(
            name='ecrandecouverte',
            options={
                'ordering': ['ordre', 'cree_le'],
                'verbose_name': 'écran « Découvrir TCHILMIN »',
                'verbose_name_plural': 'écrans « Découvrir TCHILMIN »',
            },
        ),
        migrations.AlterModelOptions(
            name='parametrespoufiret',
            options={
                'verbose_name': 'paramètres TCHILMIN',
                'verbose_name_plural': 'paramètres TCHILMIN',
            },
        ),
        migrations.AlterField(
            model_name='impressionpubpoufiret',
            name='pub',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE, related_name='impressions',
                to='publicites.pubpoufiret', verbose_name='pub TCHILMIN'),
        ),
        migrations.AlterField(
            model_name='parametrespoufiret',
            name='pubs_maison_actives',
            field=models.BooleanField(default=False, verbose_name='pubs TCHILMIN actives'),
        ),
        migrations.AlterField(
            model_name='parametrespoufiret',
            name='frequence_pub_maison',
            field=models.PositiveIntegerField(
                default=3, verbose_name='fréquence (une pub TCHILMIN toutes les N pubs partenaires)'),
        ),
        migrations.AlterField(
            model_name='parametrespoufiret',
            name='duree_affichage_secondes',
            field=models.PositiveIntegerField(
                default=5, verbose_name="durée d'affichage d'une pub TCHILMIN (secondes)"),
        ),
        migrations.AlterField(
            model_name='parametrespoufiret',
            name='parcours_actif',
            field=models.BooleanField(
                default=False, verbose_name='parcours « Découvrir TCHILMIN » actif'),
        ),
    ]
