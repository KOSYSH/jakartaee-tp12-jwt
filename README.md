# TP 12 — API REST sécurisée avec JWT

L’API authentifie un compte MariaDB avec Spring Security. Si les identifiants sont valides, JJWT crée un jeton signé. Le client joint ensuite ce jeton à chaque requête protégée. Le serveur vérifie sa signature et son expiration, puis charge les rôles du compte. L’API fonctionne sans session HTTP.

## 1. Préparer la base et la configuration

Ouvrir le projet Maven dans IntelliJ IDEA avec Java 17 ou supérieur. Créer la base `security_db` sur une instance de démonstration et un compte dédié. Avec le profil `demo`, Hibernate crée les tables et l’application initialise les comptes `lab_user` et `lab_admin`. Leurs mots de passe sont hachés avec BCrypt.

Dans **Run → Edit Configurations**, sélectionner la classe principale `SpringJwtApiApplication`. Ajouter les arguments `--server.port=18172 --spring.profiles.active=demo`. Renseigner les variables suivantes dans la configuration locale.

| Variable | Valeur à fournir |
| --- | --- |
| `JWT_DB_URL` | URL de la base, par exemple `jdbc:mariadb://127.0.0.1:3306/security_db` |
| `JWT_DB_USER`, `JWT_DB_PASSWORD` | Identifiants du compte de base de données |
| `JWT_SECRET_BASE64` | Clé aléatoire de 32 octets encodée en Base64, générée avec `openssl rand -base64 32` |
| `TP12_USER_PASSWORD`, `TP12_ADMIN_PASSWORD` | Mots de passe des comptes de démonstration |

## 2. Démarrer l’API dans IntelliJ IDEA

![Application SpringJwtApiApplication démarrée dans IntelliJ IDEA](captures/03-demarrage-intellij.jpg)

Cliquer sur **Run** et attendre que la console confirme le démarrage de Tomcat et de `SpringJwtApiApplication`. Si la configuration utilise un autre port, reporter ce port dans les requêtes.

## 3. Obtenir un jeton

Dans Postman, envoyer `POST /api/auth/login` avec le nom d’utilisateur et le mot de passe dans un corps JSON.

```http
POST /api/auth/login
Content-Type: application/json

{"username":"lab_user","password":"<mot de passe local>"}
```

Un corps incomplet renvoie **400**. Un mot de passe incorrect renvoie **401**. Des identifiants valides renvoient **200** avec `username`, `type` et `token`. Copier la valeur de `token` pour l’étape suivante.

![Connexion à l'API dans Postman avec un retour HTTP 200](captures/01-connexion-postman.png)

Le premier essai du TP utilisait le compte `user` sur le port 8080. Le mot de passe et le jeton sont masqués dans la capture. Utiliser le compte `lab_user` et le port de la configuration actuelle.

## 4. Consulter le profil

```http
GET /api/user/profile
Authorization: Bearer <jeton lab_user>
```

Un jeton valide renvoie **200** et le nom de l’utilisateur. Une requête sans jeton ou avec un jeton mal formé renvoie **401**.

![Requête GET du profil sans jeton dans Postman et réponse HTTP 401](captures/04-profil-sans-jeton-postman.jpg)

Dans **Authorization**, choisir **Bearer Token**, coller le jeton, puis envoyer de nouveau la requête.

![Requête GET du profil dans Postman avec un jeton masqué et HTTP 200](captures/02-profil-postman.png)

La capture du TP initial montre le compte `user`. Le profil de démonstration actuel utilise `lab_user`.

## 5. Vérifier les rôles

```http
GET /api/admin/status
Authorization: Bearer <jeton>
```

L’API renvoie **403** avec le jeton de `lab_user` car le compte est authentifié et possède seulement le rôle `USER`. Se connecter avec `lab_admin` via `POST /api/auth/login`, puis rejouer la requête avec son jeton. L’API renvoie **200** et `{"status":"admin-access"}`.
