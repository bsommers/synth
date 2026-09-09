package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.io.*;
import java.util.Base64;

@RestController
public class InterprocDeserController {
    private Object unpackBytes(byte[] raw) throws Exception {
        // GOLD: CWE-502
        return new ObjectInputStream(new ByteArrayInputStream(raw)).readObject();
    }

    @GetMapping("/interproc_pickle")
    public String handleDeser(@RequestParam String b64) throws Exception {
        // SOURCE: CWE-502
        byte[] decoded = Base64.getDecoder().decode(b64);
        return String.valueOf(unpackBytes(decoded));
    }
}
