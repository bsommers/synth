package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.util.Map;

@RestController
public class SafeInterprocDeserController {
    private Map unpackBytes(String json) throws Exception {
        return new ObjectMapper().readValue(json, Map.class);
    }

    private Map decodeAndParse(String text) throws Exception {
        if (!text.startsWith("{")) {
            throw new IllegalArgumentException("not json");
        }
        return unpackBytes(text);
    }

    @GetMapping("/safe_pickle")
    public Map handleSafe(@RequestParam String data) throws Exception {
        return decodeAndParse(data);
    }
}
