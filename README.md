# TP12 · API REST sécurisée avec JWT

Authentification avec Spring Security, stockage des comptes avec JPA et MariaDB, et jeton signé via JJWT. Le filtre valide le jeton à chaque requête protégée. La config ne crée pas de session HTTP. Le rôle `USER` consulte son profil. Le rôle `ADMIN` accède aussi à l’endpoint d’administration.

[Consigne du TP12](https://mliaedu.toubkalit.com/student/courses/17/labs/211)

## Exécution locale

1. Créer la base `security_db` et un compte MariaDB dédié qui dispose des droits nécessaires sur cette base. Fournir les paramètres via les variables d’environnement ci-dessous.
2. Activer le profil `demo` pour créer les comptes fictifs `lab_user` et `lab_admin` lors du premier démarrage. Les mots de passe sont hachés avec BCrypt. Utiliser une base de démonstration dédiée.
3. Compiler, démarrer puis vérifier dans un second terminal avec les mêmes identifiants de démonstration.

```bash
export JWT_DB_URL=jdbc:mariadb://127.0.0.1:3306/security_db
export JWT_DB_USER=jwt_lab
read -rs -p 'Mot de passe MariaDB : ' JWT_DB_PASSWORD
export JWT_DB_PASSWORD
export JWT_SECRET_BASE64="$(openssl rand -base64 32)"
read -rs -p 'Mot de passe du compte lab_user : ' TP12_USER_PASSWORD
export TP12_USER_PASSWORD
read -rs -p 'Mot de passe du compte lab_admin : ' TP12_ADMIN_PASSWORD
export TP12_ADMIN_PASSWORD
./mvnw package
java -jar target/spring-jwt-api-0.0.1-SNAPSHOT.jar --server.port=18062 --spring.profiles.active=demo
```

```bash
python3 verification/verifier.py
```

| Vérification | Réponse attendue |
| --- | --- |
| `POST /api/auth/login` avec un compte valide | 200, `token`, `type` et `username` |
| Connexion avec corps incomplet ou identifiants invalides | 400 ou 401 |
| `GET /api/user/profile` sans jeton ou avec un jeton mal formé | 401 |
| Profil avec le jeton d’un utilisateur authentifié | 200 |
| `GET /api/admin/status` avec le rôle USER | 403 |
| Administration avec le rôle ADMIN | 200 |

La [collection Postman](verification/TP12.postman_collection.json) permet de rejouer les requêtes. Définir `baseUrl` et les mots de passe par environnement local. Les jetons restent dans Postman ou en mémoire dans le script Python.

Les neuf contrôles ont été exécutés sur l’instance locale. Voir le [résultat du script](verification/resultats-locaux.txt) et la [capture DeskDive](captures/01-verification-api.jpg).
