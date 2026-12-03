// phase10-generated
using System;
using System.Linq;
using System.Diagnostics;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;
using Microsoft.CodeAnalysis.CSharp.Scripting;

namespace Synth.Phase10.Cwe094
{
    [ApiController]
    [Route("api/[controller]")]
    public class Phase10Vuln094 : ControllerBase
    {
        private string Finish(string value)
        {
            // GOLD: CWE-094
            CSharpScript.EvaluateAsync(value);
            return value;
        }
        [HttpGet("phase10")]
        public string Handle([FromQuery] string raw)
        {
            // SOURCE: CWE-094
            string acc = raw;
            int i = 0;
            while (i < 1)
            {
                acc += raw;
                i++;
            }
            string payload = acc;
            return Finish(payload);
        }
    }
}
