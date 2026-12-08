
package com.student.controller;

import com.student.entity.Student;
import com.student.service.StudentService;

import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;

@Controller
public class StudentController {

    private final StudentService studentService;

    public StudentController(StudentService studentService) {
        this.studentService = studentService;
    }

    // Home page
    @GetMapping("/")
    public String home() {
        return "index";
    }

    // Show registration form
    @GetMapping("/students/new")
    public String showRegisterForm(Model model) {

        model.addAttribute("student", new Student());

        return "register";
    }

    // Save student
    @PostMapping("/students/save")
    public String saveStudent(@ModelAttribute Student student) {

        studentService.saveStudent(student);

        return "redirect:/students";
    }

    // Display all students
    @GetMapping("/students")
    public String listStudents(Model model) {

        model.addAttribute(
                "students",
                studentService.getAllStudents()
        );

        return "students";
    }

    // Show edit form
    @GetMapping("/students/edit/{id}")
    public String editStudent(@PathVariable Long id, Model model) {

        model.addAttribute(
                "student",
                studentService.getStudentById(id)
        );

        return "register";
    }

    // Update student
    @PostMapping("/students/update/{id}")
    public String updateStudent(
            @PathVariable Long id,
            @ModelAttribute Student student) {

        studentService.updateStudent(id, student);

        return "redirect:/students";
    }

    // Delete student
    @GetMapping("/students/delete/{id}")
    public String deleteStudent(@PathVariable Long id) {

        studentService.deleteStudent(id);

        return "redirect:/students";
    }
}
