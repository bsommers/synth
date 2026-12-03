// phase10-generated
using System;
using System.Linq;
using System.Diagnostics;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Phase10.Cwe079
{
    [ApiController]
    [Route("api/[controller]")]
    public class Phase10Vuln079 : ControllerBase
    {
        private string Finish(string value)
        {
            // GOLD: CWE-079
            var page = value;
            return value;
        }
        [HttpGet("phase10")]
        public string Handle([FromQuery] string raw)
        {
            // SOURCE: CWE-079
            string acc = raw;
            int i = 0;
            while (i < 1)
            {
                acc += raw;
                i++;
            }
            string payload = "<div>" + acc + "</div>";
            return Finish(payload);
        }
    }
}
