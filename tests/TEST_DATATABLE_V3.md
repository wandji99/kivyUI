# 🧪 Test UDataTable V3

Guide pour tester les nouvelles fonctionnalités de UDataTable V3.

## 🚀 Lancement rapide

### Linux/Mac

```bash
./run_test_v3.sh
```

### Windows

```bash
run_test_v3.bat
```

### Manuel

```bash
# Depuis la racine du projet
python3 tests/test_datatable_v3.py
```

## 📋 Fonctionnalités testées

### 1. Recherche et filtrage

- Tapez dans la barre de recherche en haut
- La recherche filtre en temps réel
- Cherche dans les colonnes : nom, email, rôle
- Affiche le nombre de résultats

**Test** : Tapez "alice" → Devrait afficher 1 résultat

### 2. Multi-sélection

- Cliquez sur les checkboxes à gauche de chaque ligne
- Utilisez le checkbox dans l'en-tête pour tout sélectionner
- Le compteur s'affiche dans la toolbar

**Test** : Sélectionnez 3 lignes → Toolbar affiche "3 ligne(s) sélectionnée(s)"

### 3. Actions sur lignes

- 3 boutons d'action à droite de chaque ligne :
  - ✎ Éditer
  - 👁 Voir
  - 🗑 Supprimer
- Cliquez sur une action → Message dans la console

**Test** : Cliquez sur ✎ pour Alice → Console affiche "✎ Éditer: Alice Martin"

### 4. Formatters de données

- **Salaire** : Formaté avec espaces (75 000 €)
- **Date** : Format français (15/01/2024)
- **Statut** : Avec icône (✓ Actif ou ✗ Inactif)

**Test** : Vérifiez que les salaires ont des espaces et le symbole €

### 5. Export de données

- Boutons CSV et JSON dans la toolbar (en haut à droite)
- Cliquez pour exporter
- Les données exportées s'affichent dans la console

**Test** : Cliquez sur "CSV" → Console affiche le contenu CSV

### 6. Tri

- Cliquez sur les en-têtes de colonnes
- Indicateur de tri (↑↓) s'affiche
- Fonctionne avec la recherche active

**Test** : Cliquez sur "Nom" → Tri alphabétique avec indicateur ↑

### 7. Pagination

- 5 lignes par page
- Navigation avec ‹ 1 2 › en bas
- Fonctionne avec la recherche

**Test** : Cliquez sur "2" → Affiche les lignes 6-8

### 8. Loading state

- Bouton "Simuler chargement" en bas
- Overlay semi-transparent pendant 2 secondes

**Test** : Cliquez sur "Simuler chargement" → Overlay apparaît

## 🎮 Boutons de contrôle

En bas du tableau, 4 boutons de test :

1. **Sélectionner tout** : Sélectionne toutes les lignes (filtrées)
2. **Désélectionner** : Désélectionne toutes les lignes
3. **Afficher sélection** : Affiche les lignes sélectionnées dans la console
4. **Simuler chargement** : Active le loading state pendant 2s

## 📊 Données de test

8 utilisateurs avec :

- ID, Nom, Email, Rôle, Statut, Date, Salaire
- Différents rôles : Admin, User, Manager
- Différents statuts : Actif, Inactif
- Salaires de 55 000 € à 90 000 €

## 🔍 Scénarios de test

### Scénario 1 : Recherche et sélection

1. Tapez "admin" dans la recherche
2. Devrait afficher 2 résultats (Alice et Emma)
3. Cliquez sur "Sélectionner tout"
4. Devrait sélectionner les 2 lignes filtrées
5. Cliquez sur "Afficher sélection"
6. Console affiche Alice et Emma

### Scénario 2 : Actions et formatters

1. Trouvez la ligne de Gabrielle Roux
2. Vérifiez que le salaire est "90 000 €"
3. Vérifiez que la date est au format "22/03/2024"
4. Cliquez sur 👁 (voir)
5. Console affiche les détails

### Scénario 3 : Tri et pagination

1. Cliquez sur l'en-tête "Salaire"
2. Devrait trier par salaire croissant
3. Bob Dupont (55 000 €) devrait être en premier
4. Cliquez sur page "2"
5. Devrait afficher les 3 dernières lignes

### Scénario 4 : Export

1. Tapez "actif" dans la recherche
2. Devrait afficher 6 résultats
3. Cliquez sur "CSV"
4. Console affiche CSV avec 6 lignes (+ header)
5. Cliquez sur "JSON"
6. Console affiche JSON avec 6 objets

### Scénario 5 : Suppression

1. Cliquez sur 🗑 pour Bob Dupont
2. Console affiche "🗑 Supprimer: Bob Dupont"
3. Bob disparaît du tableau
4. Total passe de 8 à 7 lignes

## 📝 Messages console attendus

### Recherche

```
🔍 Recherche: "alice"
   Résultats: 1 ligne(s)
```

### Sélection

```
✓ Sélection: 3 ligne(s)
```

### Action

```
⚡ Action "edit" sur: Alice Martin (index 0)
✎ Éditer: Alice Martin
```

### Tri

```
🔄 Tri par "name" ↑
```

### Sélection affichée

```
📋 Lignes sélectionnées (2):
   - Alice Martin (alice@example.com)
   - Emma Petit (emma@example.com)
```

## ✅ Checklist de validation

- [ ] Recherche fonctionne en temps réel
- [ ] Multi-sélection avec checkboxes
- [ ] Select all sélectionne toutes les lignes filtrées
- [ ] Actions (edit, view, delete) fonctionnent
- [ ] Formatters appliqués (salaire, date, statut)
- [ ] Export CSV génère le bon format
- [ ] Export JSON génère le bon format
- [ ] Tri fonctionne avec recherche active
- [ ] Pagination fonctionne avec recherche active
- [ ] Loading state s'affiche correctement
- [ ] Suppression met à jour le tableau
- [ ] Tous les événements sont loggés dans la console

## 🐛 Problèmes connus

Aucun problème connu pour le moment.

## 💡 Astuces

1. **Console** : Gardez la console visible pour voir les événements
2. **Recherche** : Essayez différents termes (nom, email, rôle)
3. **Sélection** : Testez avec et sans recherche active
4. **Export** : Les données exportées sont celles filtrées
5. **Suppression** : Supprimez une ligne pour tester la mise à jour

## 📚 Documentation

Pour plus d'informations, consultez :

- [Documentation V3](../docs/UDATATABLE_V3.md)
- [Plan d'amélioration](../UDATATABLE_V3_PLAN.md)
- [Résumé complet](../UDATATABLE_V3_COMPLETE.md)

---

**Bon test !** 🚀
