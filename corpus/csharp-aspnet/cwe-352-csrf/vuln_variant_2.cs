using System;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe352
{
    [ApiController]
    [Route("api/[controller]")]
    public class ProfileController : ControllerBase
    {
        // Vulnerable: Email change endpoint lacks CSRF token validation
        // GOLD: CWE-352
        [HttpPost("update-email")]
        public void UpdateEmail([FromQuery] string newEmail)
        {
            ProfileManager.SetEmail(newEmail);
        }
    }

    internal static class ProfileManager
    {
        public static void SetEmail(string email) { }
    }
}
