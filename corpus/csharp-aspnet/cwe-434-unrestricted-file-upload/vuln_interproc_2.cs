// phase10-generated
using System;
using System.Linq;
using System.Diagnostics;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Phase10.Cwe434
{
    [ApiController]
    [Route("api/[controller]")]
    public class Phase10Vuln434 : ControllerBase
    {
        private string Finish(string value)
        {
            // GOLD: CWE-434
            System.IO.File.WriteAllText(value, "x");
            return value;
        }
        [HttpGet("phase10")]
        public string Handle([FromQuery] string raw)
        {
            // SOURCE: CWE-434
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
