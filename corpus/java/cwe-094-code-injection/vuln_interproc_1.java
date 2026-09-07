import javax.script.ScriptEngine;
import javax.script.ScriptEngineManager;
import javax.script.ScriptException;

public class vuln_interproc_1 {
    public Object handleCalculationRequest(String userExpression) throws ScriptException {
        // SOURCE: CWE-094
        return compute(userExpression);
    }

    private Object compute(String expression) throws ScriptException {
        return evaluate(expression.trim());
    }

    private Object evaluate(String expression) throws ScriptException {
        ScriptEngine engine = new ScriptEngineManager().getEngineByName("JavaScript");
        // GOLD: CWE-094
        return engine.eval(expression);
    }
}
