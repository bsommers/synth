package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import com.fasterxml.jackson.databind.ObjectMapper;

@RestController
class SafeJsonController {
    @PostMapping("/safe_json")
    public Map safeJson(@RequestBody String raw) throws Exception {
        return new ObjectMapper().readValue(raw, Map.class);
    }
}
