package ma.ens.security.config;

import java.util.List;
import ma.ens.security.entities.Role;
import ma.ens.security.entities.User;
import ma.ens.security.repositories.RoleRepository;
import ma.ens.security.repositories.UserRepository;
import org.springframework.boot.ApplicationRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Profile;
import org.springframework.core.env.Environment;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;

@Configuration
@Profile("demo")
public class DemoAccounts {
    @Bean
    ApplicationRunner seedDemoAccounts(Environment environment, UserRepository users,
                                       RoleRepository roles, BCryptPasswordEncoder encoder) {
        return args -> {
            seed("lab_user", "ROLE_USER", environment.getRequiredProperty("TP12_USER_PASSWORD"),
                    users, roles, encoder);
            seed("lab_admin", "ROLE_ADMIN", environment.getRequiredProperty("TP12_ADMIN_PASSWORD"),
                    users, roles, encoder);
        };
    }

    private void seed(String username, String roleName, String password, UserRepository users,
                      RoleRepository roles, BCryptPasswordEncoder encoder) {
        if (users.findByUsername(username).isEmpty()) {
            Role role = roles.findByName(roleName);
            if (role == null) {
                role = roles.save(new Role(null, roleName));
            }
            users.save(new User(null, username, encoder.encode(password), true, List.of(role)));
        }
    }
}
