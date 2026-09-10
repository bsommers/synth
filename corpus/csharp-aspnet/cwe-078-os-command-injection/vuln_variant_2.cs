using System;
using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe078
{
    [ApiController]
    [Route("api/[controller]")]
    public class PingController : ControllerBase
    {
        [HttpGet("ping")]
        public void PingHost([FromQuery] string host)
        {
            var psi = new ProcessStartInfo
            {
                FileName = "ping",
                Arguments = "-c 4 " + host,
                UseShellExecute = true
            };
            // GOLD: CWE-078
            Process.Start(psi);
        }
    }
}
