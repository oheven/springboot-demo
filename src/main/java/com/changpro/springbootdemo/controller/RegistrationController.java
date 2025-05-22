package com.changpro.springbootdemo.controller;

import com.changpro.springbootdemo.model.User;
import com.changpro.springbootdemo.service.UserService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.validation.BindingResult;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.ModelAttribute;
import org.springframework.web.bind.annotation.PostMapping;
// import javax.validation.Valid; // @Valid can be added later if detailed validation is implemented

@Controller
public class RegistrationController {

    private final UserService userService;

    @Autowired
    public RegistrationController(UserService userService) {
        this.userService = userService;
    }

    @GetMapping("/register")
    public String showRegistrationForm(Model model) {
        model.addAttribute("user", new User());
        return "register"; // This should be the name of your Thymeleaf template for registration
    }

    @PostMapping("/register")
    public String processRegistration(
            // @Valid // Uncomment if/when @Valid annotations are added to User model
            @ModelAttribute("user") User user,
            BindingResult bindingResult,
            Model model) {

        // Example of a simple custom validation (e.g., if username already exists)
        // This would typically involve a check against the database via the UserService.
        // For now, we'll keep it simple and assume such checks might be added later.
        // if (userService.userExists(user.getUsername())) { // Assuming a method like userExists
        //     bindingResult.rejectValue("username", "error.user", "Username already exists.");
        // }

        if (bindingResult.hasErrors()) {
            // If there are validation errors, return to the registration form
            // The "user" object with its entered values and errors will be passed back to the view
            return "register";
        }

        userService.saveUser(user);

        // Redirect to the login page with a parameter indicating successful registration
        return "redirect:/login?registered";
    }
}
