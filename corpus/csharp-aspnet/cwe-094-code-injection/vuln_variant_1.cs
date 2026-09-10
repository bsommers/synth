using System;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;
using Microsoft.CodeAnalysis.CSharp.Scripting;

namespace Synth.Corpus.CsharpAspnet.Cwe094
{
    [ApiController]
    [Route("api/[controller]")]
    public class CalculatorController : ControllerBase
    {
        [HttpGet("calculate")]
        public async Task<object> ExecuteCalculation([FromQuery] string formula)
        {
            // GOLD: CWE-094
            return await CSharpScript.EvaluateAsync(formula);
        }
    }
}
