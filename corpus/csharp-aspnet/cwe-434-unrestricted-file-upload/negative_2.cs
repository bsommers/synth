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
    public class Phase10Allow434 : ControllerBase
    {
        [HttpGet("allow")]
        public string Allow([FromQuery] string raw)
        {
            string chosen = raw == "127.0.0.1" ? raw : "127.0.0.1";
            System.IO.File.WriteAllText("/var/uploads/" + System.IO.Path.GetFileName(chosen), "x");
            return chosen;
        }
    }
}
