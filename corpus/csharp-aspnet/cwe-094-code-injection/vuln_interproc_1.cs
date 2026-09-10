using System;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;
using Microsoft.CodeAnalysis.CSharp.Scripting;

namespace Synth.Corpus.CsharpAspnet.Cwe094
{
    [ApiController]
    [Route("api/[controller]")]
    public class ExpressionController : ControllerBase
    {
        private async Task<object> RunScriptAsync(string snippet)
        {
            // GOLD: CWE-094
            return await CSharpScript.EvaluateAsync(snippet);
        }

        [HttpGet("expression")]
        // SOURCE: CWE-094
        public async Task<object> ProcessUserExpression([FromQuery] string expression)
        {
            return await RunScriptAsync(expression);
        }
    }
}
