// phase10-generated
using System;
using System.Linq;
using System.Diagnostics;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Phase10.Cwe022
{
    [ApiController]
    [Route("api/[controller]")]
    public class Phase10Vuln022 : ControllerBase
    {
        private string Finish(string value)
        {
            // GOLD: CWE-022
            var data = System.IO.File.ReadAllText(value);
            return value;
        }
        [HttpGet("phase10")]
        public string Handle([FromQuery] string raw)
        {
            // SOURCE: CWE-022
            string acc = raw;
            int i = 0;
            while (i < 1)
            {
                acc += raw;
                i++;
            }
            string payload = "/var/data/" + acc;
            return Finish(payload);
        }
    }
}
