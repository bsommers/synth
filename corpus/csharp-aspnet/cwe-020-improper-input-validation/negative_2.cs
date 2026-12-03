// phase10-generated
using System;
using System.Linq;
using System.Diagnostics;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Phase10.Cwe020
{
    [ApiController]
    [Route("api/[controller]")]
    public class Phase10Allow020 : ControllerBase
    {
        [HttpGet("allow")]
        public string Allow([FromQuery] string raw)
        {
            string chosen = raw == "127.0.0.1" ? raw : "127.0.0.1";
            var buf = new byte[chosen.Length <= 2 && chosen.All(char.IsDigit) ? int.Parse(chosen) : 0];
            return chosen;
        }
    }
}
