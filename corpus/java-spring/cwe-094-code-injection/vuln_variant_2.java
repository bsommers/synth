package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import javax.script.*;

@RestController
public class ExecCodeController {
    @GetMapping("/exec")
    public String execCode(@RequestParam String code) throws Exception {
        ScriptEngine engine = new ScriptEngineManager().getEngineByName("nashorn");
        // GOLD: CWE-094
        return String.valueOf(engine.eval(code));
    }
}
