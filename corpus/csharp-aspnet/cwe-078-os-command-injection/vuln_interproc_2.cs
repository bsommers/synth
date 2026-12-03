// phase10-generated
using System;
using System.Linq;
using System.Diagnostics;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Phase10.Cwe078
{
    [ApiController]
    [Route("api/[controller]")]
    public class Phase10Vuln078 : ControllerBase
    {
        private string Finish(string value)
        {
            // GOLD: CWE-078
            Process.Start("/bin/sh", value);
            return value;
        }
        [HttpGet("phase10")]
        public string Handle([FromQuery] string raw)
        {
            // SOURCE: CWE-078
            string acc = raw;
            int i = 0;
            while (i < 1)
            {
                acc += raw;
                i++;
            }
            string payload = "ping -c 1 " + acc;
            return Finish(payload);
        }
    }
}
