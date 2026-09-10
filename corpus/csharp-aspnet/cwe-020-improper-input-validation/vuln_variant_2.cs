using System;
using System.Text.RegularExpressions;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe020
{
    [ApiController]
    [Route("api/[controller]")]
    public class ValidationController : ControllerBase
    {
        [HttpGet("validate-email")]
        public bool ValidateEmailAddress([FromQuery] string rawEmail)
        {
            // Catastrophic backtracking vulnerability without regex timeout
            // GOLD: CWE-020
            return Regex.IsMatch(rawEmail, @"^([a-zA-Z0-9]+)+$");
        }
    }
}
