using System;
using System.Text.RegularExpressions;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe020
{
    [ApiController]
    [Route("api/[controller]")]
    public class SafeRedirectController : ControllerBase
    {
        [HttpGet("validate-redirect-safe")]
        public bool ValidateRedirectUrlSafe([FromQuery] string targetUrl)
        {
            return Regex.IsMatch(targetUrl, @"^https://example\.com(/.*)?$");
        }
    }
}
