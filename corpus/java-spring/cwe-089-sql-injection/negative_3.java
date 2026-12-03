// phase10-generated
package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class Phase10Charset089 {
    @GetMapping("/phase10/charset/089")
    public String charset(@RequestParam String raw) {
        int i = 0;
        while (i < raw.length()) {
            if ("0123456789.".indexOf(raw.charAt(i)) < 0) {
                return "rejected";
            }
            i++;
        }
        return "checked";
    }
}
