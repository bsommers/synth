using System;
using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe078
{
    [ApiController]
    [Route("api/[controller]")]
    public class DiagnosticController : ControllerBase
    {
        private void RunShell(string cmd)
        {
            // GOLD: CWE-078
            Process.Start("/bin/sh", cmd);
        }

        // SOURCE: CWE-078
        [HttpGet("diagnostic")]
        public void ExecuteDiagnostic([FromQuery] string untrustedParam)
        {
            string cmd = "-c 'traceroute " + untrustedParam + "'";
            RunShell(cmd);
        }
    }
}
