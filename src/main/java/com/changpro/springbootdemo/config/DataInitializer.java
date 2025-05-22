package com.changpro.springbootdemo.config;

import com.changpro.springbootdemo.model.Role;
import com.changpro.springbootdemo.model.User;
import com.changpro.springbootdemo.repository.UserRepository;
import com.changpro.springbootdemo.service.UserService;
import org.springframework.boot.CommandLineRunner;
import org.springframework.stereotype.Component;
import java.util.HashSet;
import java.util.Set;

@Component
public class DataInitializer implements CommandLineRunner {

    private final UserService userService;
    private final UserRepository userRepository;

    // Using constructor injection
    public DataInitializer(UserService userService, UserRepository userRepository) {
        this.userService = userService;
        this.userRepository = userRepository;
    }

    @Override
    public void run(String... args) throws Exception {
        System.out.println("DataInitializer: Checking for initial data...");

        // Create Admin User
        if (userRepository.findByUsername("admin").isEmpty()) {
            User adminUser = new User();
            adminUser.setUsername("admin");
            adminUser.setPassword("adminpassword"); // Will be encoded by userService
            
            Set<Role> adminRoles = new HashSet<>();
            adminRoles.add(Role.ROLE_ADMIN);
            adminRoles.add(Role.ROLE_USER);
            adminUser.setRoles(adminRoles);
            
            adminUser.setEnabled(true);
            userService.saveUser(adminUser); // UserService handles encoding and default role if needed
            System.out.println("DataInitializer: Admin user created (username: admin, password: adminpassword)");
        } else {
            System.out.println("DataInitializer: Admin user already exists.");
        }

        // Create Regular User
        if (userRepository.findByUsername("user").isEmpty()) {
            User regularUser = new User();
            regularUser.setUsername("user");
            regularUser.setPassword("userpassword"); // Will be encoded by userService
            
            Set<Role> userRoles = new HashSet<>();
            userRoles.add(Role.ROLE_USER);
            regularUser.setRoles(userRoles); // UserService would set ROLE_USER if empty, but explicit here
            
            regularUser.setEnabled(true);
            userService.saveUser(regularUser);
            System.out.println("DataInitializer: Regular user created (username: user, password: userpassword)");
        } else {
            System.out.println("DataInitializer: Regular user already exists.");
        }
        
        System.out.println("DataInitializer: Initial data check complete.");
    }
}
