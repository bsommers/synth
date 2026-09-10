using System;
using System.Text.RegularExpressions;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe020
{
    [ApiController]
    [Route("api/[controller]")]
    public class SafeHostAuthController : ControllerBase
    {
        private static readonly Regex DomainRegex = new Regex(
            @"^https?://([a-zA-Z0-9-]+\.)*trusted\.org(/.*)?$",
            RegexOptions.Compiled,
            TimeSpan.FromSeconds(1)
        );

        private bool CheckDomain(string host)
        {
            return DomainRegex.IsMatch(host);
        }

        [HttpGet("authorize-host-safe")]
        public bool AuthorizeHost([FromQuery] string untrustedHost)
        {
            if (string.IsNullOrWhiteSpace(untrustedHost) || untrustedHost.Length > 256)
            {
                return false;
            }
            return CheckDomain(untrustedHost);
        }
    }
}
