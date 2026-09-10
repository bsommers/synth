using System;
using System.Diagnostics;
using System.Text.RegularExpressions;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe078
{
    [ApiController]
    [Route("api/[controller]")]
    public class SafeDiagnosticController : ControllerBase
    {
        private void RunSafeDiagnostic(string host)
        {
            var psi = new ProcessStartInfo
            {
                FileName = "/bin/ping",
                UseShellExecute = false
            };
            psi.ArgumentList.Add("-c");
            psi.ArgumentList.Add("1");
            psi.ArgumentList.Add(host);
            Process.Start(psi);
        }

        [HttpGet("diagnostic-safe")]
        public void ExecuteDiagnostic([FromQuery] string untrustedHost)
        {
            if (Regex.IsMatch(untrustedHost, @"^[a-zA-Z0-9\.-]+$"))
            {
                RunSafeDiagnostic(untrustedHost);
            }
        }
    }
}
