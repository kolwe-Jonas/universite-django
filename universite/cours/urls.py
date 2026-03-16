from django.urls import path
from .views import liste_cours, accueil, ajouter_cours, modifier_cours, supprimer_cours, liste_enseignants, ajouter_enseignants, modifier_enseignants, supprimer_enseignants,  connexion_utilisateur, deconnexion_utilisateur

urlpatterns = [
    path('', accueil, name='accueil'),
    path('cours/', liste_cours, name='liste_cours'),
    path('ajouter/', ajouter_cours, name='ajouter_cours'),
    path('modifier/<int:id>/', modifier_cours, name='modifier_cours'),
    path('supprimer/<int:id>/', supprimer_cours, name='supprimer_cours'),

    path('enseignants/', liste_enseignants, name='liste_enseignants'),
    path('ajout/', ajouter_enseignants, name='ajouter_enseignants'),
    path('modifi/<int:id>/', modifier_enseignants, name='modifier_enseignants'),
    path('supprim/<int:id>/', supprimer_enseignants, name='supprimer_enseignants'),

    path('connexion/', connexion_utilisateur, name='connexion'), 
    path('deconnexion/', deconnexion_utilisateur, name='deconnexion')
]   
