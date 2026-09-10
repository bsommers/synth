using System;
using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe078
{
    [ApiController]
    [Route("api/[controller]")]
    public class SafeStatusController : ControllerBase
    {
        [HttpGet("status")]
        public void RunSystemStatus()
        {
            var psi = new ProcessStartInfo
            {
                FileName = "/usr/bin/uptime",
                UseShellExecute = false
            };
            Process.Start(psi);
        }
    }
}
