// phase10-generated
using System;
using System.Linq;
using System.Diagnostics;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Phase10.Cwe089
{
    [ApiController]
    [Route("api/[controller]")]
    public class Phase10Vuln089 : ControllerBase
    {
        private string Finish(string value)
        {
            // GOLD: CWE-089
            var sql = value;
            return value;
        }
        [HttpGet("phase10")]
        public string Handle([FromQuery] string raw)
        {
            // SOURCE: CWE-089
            string acc = raw;
            int i = 0;
            while (i < 1)
            {
                acc += raw;
                i++;
            }
            string payload = "SELECT '" + acc + "'";
            return Finish(payload);
        }
    }
}
