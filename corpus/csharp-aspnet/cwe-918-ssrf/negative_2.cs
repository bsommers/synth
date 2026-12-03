// phase10-generated
using System;
using System.Linq;
using System.Diagnostics;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Phase10.Cwe918
{
    [ApiController]
    [Route("api/[controller]")]
    public class Phase10Allow918 : ControllerBase
    {
        [HttpGet("allow")]
        public string Allow([FromQuery] string raw)
        {
            string chosen = raw == "127.0.0.1" ? raw : "127.0.0.1";
            new System.Net.Http.HttpClient().GetAsync("https://example.test/health");
            return chosen;
        }
    }
}
