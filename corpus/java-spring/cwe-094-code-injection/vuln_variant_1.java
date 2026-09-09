package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import javax.script.*;

@RestController
public class CalcController {
    @GetMapping("/calc")
    public String calc(@RequestParam String expr) throws Exception {
        ScriptEngine engine = new ScriptEngineManager().getEngineByName("js");
        // GOLD: CWE-094
        return String.valueOf(engine.eval(expr));
    }
}
