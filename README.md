# TP 12 — API REST sécurisée avec JWT

Spring Security authentifie les comptes MariaDB. JJWT signe les jetons utilisés pour accéder aux routes protégées.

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

![Connexion à l'API dans Postman avec un retour HTTP 200](captures/01-connexion-postman.png)

Copier le jeton renvoyé avec **200 OK**. Les captures initiales utilisent `user` sur le port 8080. La démo IntelliJ utilise `lab_user` sur le port 18172.

## 4. Consulter le profil

```http
GET /api/user/profile
Authorization: Bearer <jeton lab_user>
```

Dans **Authorization**, sélectionner **Bearer Token**, coller le jeton, puis envoyer la requête.

![Profil utilisateur dans Postman avec un jeton masqué et HTTP 200](captures/02-profil-postman.png)

**200 OK** affiche le nom de l’utilisateur.

![Requête GET du profil sans jeton dans Postman et réponse HTTP 401](captures/04-profil-sans-jeton-postman.jpg)

Sans jeton, le profil renvoie **401 Unauthorized**.

![Requête GET du profil avec un jeton invalide dans Postman et réponse HTTP 401](captures/05-profil-jeton-invalide-postman.jpg)

Un jeton mal formé renvoie également **401 Unauthorized**.

## 5. Vérifier les rôles

```http
GET /api/admin/status
Authorization: Bearer <jeton>
```

![Accès à la route administrateur avec le jeton de lab_user et réponse HTTP 403](captures/06-admin-refuse-postman.jpg)

Le jeton de `lab_user` reçoit **403 Forbidden** sur la route réservée au rôle `ADMIN`.

![Accès à la route administrateur avec le jeton de lab_admin et réponse HTTP 200](captures/07-admin-autorise-postman.jpg)

Se connecter avec `lab_admin` puis rejouer la requête avec son jeton. **200 OK** confirme l’accès administrateur.
