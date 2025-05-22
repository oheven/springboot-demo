package com.changpro.springbootdemo.controller;

import com.changpro.springbootdemo.model.User;
import com.changpro.springbootdemo.repository.UserRepository;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.request.MockMvcRequestBuilders;
import org.springframework.transaction.annotation.Transactional;

import java.util.Optional;

import static org.hamcrest.Matchers.instanceOf;
import static org.junit.jupiter.api.Assertions.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

@SpringBootTest
@AutoConfigureMockMvc
public class RegistrationControllerTests {

    @Autowired
    private MockMvc mockMvc;

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private PasswordEncoder passwordEncoder;

    private final String TEST_USERNAME = "testuser";
    private final String TEST_PASSWORD = "password";

    @BeforeEach
    @AfterEach
    public void cleanup() {
        // Clean up the test user if it exists
        userRepository.findByUsername(TEST_USERNAME).ifPresent(userRepository::delete);
    }

    @Test
    public void testShowRegistrationForm() throws Exception {
        mockMvc.perform(MockMvcRequestBuilders.get("/register"))
                .andExpect(status().isOk())
                .andExpect(view().name("register"))
                .andExpect(model().attribute("user", instanceOf(User.class)));
    }

    @Test
    @Transactional // Optional: to ensure rollback if issues, or manage cleanup manually
    public void testProcessRegistration() throws Exception {
        mockMvc.perform(MockMvcRequestBuilders.post("/register")
                        .param("username", TEST_USERNAME)
                        .param("password", TEST_PASSWORD))
                .andExpect(status().is3xxRedirection())
                .andExpect(redirectedUrl("/login?registered"));

        Optional<User> savedUserOptional = userRepository.findByUsername(TEST_USERNAME);
        assertTrue(savedUserOptional.isPresent(), "User should be saved to the database");

        User savedUser = savedUserOptional.get();
        assertEquals(TEST_USERNAME, savedUser.getUsername());
        assertNotNull(savedUser.getPassword(), "Password should not be null");
        assertNotEquals(TEST_PASSWORD, savedUser.getPassword(), "Password should be encoded");
        assertTrue(passwordEncoder.matches(TEST_PASSWORD, savedUser.getPassword()), "Encoded password should match original");
        assertFalse(savedUser.getRoles().isEmpty(), "User should have at least one role (default ROLE_USER)");
    }
}
