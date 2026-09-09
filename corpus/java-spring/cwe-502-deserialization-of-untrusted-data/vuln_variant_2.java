package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.io.*;

@RestController
public class DeserStreamController {
    @PostMapping("/stream")
    public String loadStream(@RequestBody byte[] raw) throws Exception {
        // GOLD: CWE-502
        Object obj = new ObjectInputStream(new ByteArrayInputStream(raw)).readObject();
        return String.valueOf(obj);
    }
}
