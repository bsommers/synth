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
    public class Phase10Allow022 : ControllerBase
    {
        [HttpGet("allow")]
        public string Allow([FromQuery] string raw)
        {
            string chosen = raw == "127.0.0.1" ? raw : "127.0.0.1";
            var data = System.IO.File.ReadAllText("/var/data/" + System.IO.Path.GetFileName(chosen));
            return chosen;
        }
    }
}
