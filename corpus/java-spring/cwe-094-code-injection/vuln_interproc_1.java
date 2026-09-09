package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import javax.script.*;

@RestController
public class InterprocEvalController {
    private Object runEval(String code) throws Exception {
        ScriptEngine engine = new ScriptEngineManager().getEngineByName("js");
        // GOLD: CWE-094
        return engine.eval(code);
    }

    @GetMapping("/interproc_eval")
    public String handleEval(@RequestParam String expression) throws Exception {
        // SOURCE: CWE-094
        return String.valueOf(runEval(expression));
    }
}
