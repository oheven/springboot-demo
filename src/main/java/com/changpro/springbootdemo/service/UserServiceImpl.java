package com.changpro.springbootdemo.service;

import com.changpro.springbootdemo.model.User;
import com.changpro.springbootdemo.model.Role; // Added for default role
import com.changpro.springbootdemo.repository.UserRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;

import java.util.HashSet; // Added for default role
import java.util.Set; // Added for default role

@Service
public class UserServiceImpl implements UserService {

    private final UserRepository userRepository;
    private final PasswordEncoder passwordEncoder;

    @Autowired
    public UserServiceImpl(UserRepository userRepository, PasswordEncoder passwordEncoder) {
        this.userRepository = userRepository;
        this.passwordEncoder = passwordEncoder;
    }

    @Override
    public void saveUser(User user) {
        // Encode the user's password
        user.setPassword(passwordEncoder.encode(user.getPassword()));

        // Set a default role if no roles are currently assigned
        if (user.getRoles() == null || user.getRoles().isEmpty()) {
            Set<Role> roles = new HashSet<>();
            roles.add(Role.ROLE_USER); // Assign ROLE_USER by default
            user.setRoles(roles);
        }

        // Save the user using the repository
        userRepository.save(user);
    }
}
