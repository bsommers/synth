package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.io.*;

@RestController
public class StoreAvatarController {
    @PostMapping("/store")
    public String store(@RequestParam String name, @RequestBody byte[] data) throws Exception {
        // GOLD: CWE-434
        new FileOutputStream("/var/www/uploads/" + name).write(data);
        return "saved";
    }
}
