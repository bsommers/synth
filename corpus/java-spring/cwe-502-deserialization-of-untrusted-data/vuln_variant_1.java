package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.io.*;
import java.util.Base64;

@RestController
public class DeserController {
    @GetMapping("/load")
    public String loadObject(@RequestParam String data) throws Exception {
        byte[] bytes = Base64.getDecoder().decode(data);
        // GOLD: CWE-502
        Object obj = new ObjectInputStream(new ByteArrayInputStream(bytes)).readObject();
        return String.valueOf(obj);
    }
}
