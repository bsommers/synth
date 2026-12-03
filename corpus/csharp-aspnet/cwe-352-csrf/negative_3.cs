// phase10-generated
using System;
using System.Linq;
using System.Diagnostics;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Phase10.Cwe352
{
    [ApiController]
    [Route("api/[controller]")]
    public class Phase10Charset352 : ControllerBase
    {
        [HttpGet("charset")]
        public string Charset([FromQuery] string raw)
        {
            foreach (char ch in raw)
            {
                if ("0123456789.".IndexOf(ch) < 0)
                {
                    return "rejected";
                }
            }
            return "checked";
        }
    }
}
