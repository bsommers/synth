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
    public class Phase10Vuln020 : ControllerBase
    {
        private string Finish(string value)
        {
            // GOLD: CWE-020
            var buf = new byte[int.Parse(value)];
            return value;
        }
        [HttpGet("phase10")]
        public string Handle([FromQuery] string raw)
        {
            // SOURCE: CWE-020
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
