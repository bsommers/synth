// phase10-generated
using System;
using System.Linq;
using System.Diagnostics;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Phase10.Cwe502
{
    [ApiController]
    [Route("api/[controller]")]
    public class Phase10Allow502 : ControllerBase
    {
        [HttpGet("allow")]
        public string Allow([FromQuery] string raw)
        {
            string chosen = raw == "127.0.0.1" ? raw : "127.0.0.1";
            System.Text.Json.JsonDocument.Parse(chosen);
            return chosen;
        }
    }
}
