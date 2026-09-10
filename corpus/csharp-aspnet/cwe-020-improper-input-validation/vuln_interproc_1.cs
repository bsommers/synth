using System;
using System.Text.RegularExpressions;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe020
{
    [ApiController]
    [Route("api/[controller]")]
    public class HostAuthController : ControllerBase
    {
        private bool CheckDomain(string host)
        {
            // GOLD: CWE-020
            return Regex.IsMatch(host, "trusted\\.org");
        }

        [HttpGet("authorize-host")]
        // SOURCE: CWE-020
        public bool AuthorizeHost([FromQuery] string untrustedHost)
        {
            return CheckDomain(untrustedHost);
        }
    }
}
