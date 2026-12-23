package ma.ens.security.web;

import java.util.Map;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class AdminController {
    @GetMapping("/api/admin/status")
    public Map<String, String> status() {
        return Map.of("status", "admin-access");
    }
}
