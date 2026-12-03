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
    public class Phase10Allow094 : ControllerBase
    {
        [HttpGet("allow")]
        public string Allow([FromQuery] string raw)
        {
            string chosen = raw == "127.0.0.1" ? raw : "127.0.0.1";
            CSharpScript.EvaluateAsync("1");
            return chosen;
        }
    }
}
