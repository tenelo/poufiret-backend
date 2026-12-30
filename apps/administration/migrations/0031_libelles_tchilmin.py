"""Libellés « TCHILMIN » (ex-Poufiret) : droit et actions du journal.
Aucune colonne ni donnée modifiée."""
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('administration', '0030_gerer_pubs_poufiret'),
    ]

    operations = [
        migrations.AlterField(
            model_name='permissionsadmin',
            name='gerer_pubs_poufiret',
            field=models.BooleanField(
                default=False,
                verbose_name='Gérer les pubs TCHILMIN et le parcours « Découvrir TCHILMIN »',
            ),
        ),
        migrations.AlterField(
            model_name='journalmoderation',
            name='action',
            field=models.CharField(
                choices=[
                    ('suspendre', 'Suspension'),
                    ('reactiver', 'Réactivation'),
                    ('bannir', 'Bannissement'),
                    ('supprimer_soft', 'Suppression douce'),
                    ('supprimer_hard', 'Suppression définitive'),
                    ('restaurer', 'Restauration (annule suppression douce)'),
                    ('accorder_faveur', "Octroi d'une faveur"),
                    ('retirer_faveur', "Retrait d'une faveur"),
                    ('accepter_partenaire', 'Demande partenaire acceptée'),
                    ('rejeter_partenaire', 'Demande partenaire rejetée'),
                    ('creer_partenaire', "Création d'un partenaire (démarcheur)"),
                    ('pub_paiement_ok', 'Publicité : paiement confirmé'),
                    ('pub_valider', 'Publicité validée'),
                    ('pub_rejeter', 'Publicité rejetée'),
                    ('pub_terminer', 'Publicité terminée'),
                    ('pub_annuler', 'Publicité : soumission annulée'),
                    ('pub_formule_creer', 'Formule pub créée'),
                    ('pub_formule_modif', 'Formule pub modifiée'),
                    ('pub_formule_suppr', 'Formule pub supprimée'),
                    ('pub_formule_desact', 'Formule pub désactivée'),
                    ('pub_formule_react', 'Formule pub réactivée'),
                    ('pub_parametres_maj', 'Paramètres pub modifiés'),
                    ('pub_stats_visibles', 'Stats pub : visibilité partenaire'),
                    ('pub_creee_admin', "Publicité créée par l'admin pour un partenaire"),
                    ('pub_reconduite_admin', "Publicité reconduite par l'admin"),
                    ('pub_poufiret_creer', 'Pub TCHILMIN créée'),
                    ('pub_poufiret_modif', 'Pub TCHILMIN modifiée'),
                    ('pub_poufiret_suppr', 'Pub TCHILMIN supprimée'),
                    ('poufiret_parcours', 'Parcours « Découvrir TCHILMIN » publié'),
                    ('poufiret_reglages', 'Réglages TCHILMIN modifiés'),
                    ('resto_fiche_modif', 'Fiche restaurant modifiée (admin)'),
                    ('resto_plat_modif', 'Plat modifié (admin)'),
                    ('resto_menu_modif', 'Menu modifié (admin)'),
                    ('partenaire_telephone_modif', 'Numéro de connexion partenaire modifié'),
                    ('geo_rapprochement_partenaire', 'Géographie partenaire rapprochée'),
                    ('partenaire_position', 'Position GPS partenaire modifiée'),
                    ('partenaire_edition', 'Fiche partenaire modifiée (admin)'),
                    ('loc_logement_modif', 'Logement modifié (admin)'),
                    ('loc_dispo_modif', 'Disponibilité de logement modifiée (admin)'),
                    ('loc_vehicule_modif', 'Véhicule modifié (admin)'),
                    ('loc_vehicule_dispo', 'Disponibilité de véhicule modifiée (admin)'),
                    ('loc_etablissement_modif', 'Fiche établissement modifiée (admin)'),
                    ('loc_hebergement_modif', 'Hébergement modifié (admin)'),
                    ('loc_hebergement_dispo', "Disponibilité d'hébergement modifiée (admin)"),
                    ('cat_creation', 'Catégorie créée'),
                    ('cat_modification', 'Catégorie modifiée'),
                    ('cat_suppression', 'Catégorie supprimée'),
                    ('cat_archivage', 'Catégorie archivée'),
                    ('cat_desarchivage', 'Catégorie désarchivée'),
                    ('param_mots_cles', 'Paramètres : mots-clés de catégorie modifiés'),
                    ('param_ordre_categ', 'Paramètres : ordre des catégories modifié'),
                    ('param_categorie_visib', 'Paramètres : catégorie affichée ou masquée'),
                    ('param_recherche_traite', 'Paramètres : terme sans résultat traité'),
                    ('param_recherche_ignore', 'Paramètres : terme sans résultat ignoré'),
                    ('avis_masque', 'Avis client masqué'),
                    ('avis_affiche', 'Avis client réaffiché'),
                    ('partenaire_masque', 'Partenaire masqué (inactif)'),
                    ('partenaire_affiche', 'Partenaire réaffiché (actif)'),
                ],
                max_length=30,
                verbose_name='action',
            ),
        ),
    ]
