using System;
using System.Text.RegularExpressions;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe020
{
    [ApiController]
    [Route("api/[controller]")]
    public class RedirectController : ControllerBase
    {
        [HttpGet("validate-redirect")]
        public bool ValidateRedirectUrl([FromQuery] string targetUrl)
        {
            // GOLD: CWE-020
            return Regex.IsMatch(targetUrl, "example\\.com");
        }
    }
}
