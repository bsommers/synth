using System;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe079
{
    [ApiController]
    [Route("api/[controller]")]
    public class WelcomeController : ControllerBase
    {
        private async Task EmitHtml(string snippet)
        {
            // GOLD: CWE-079
            await Response.WriteAsync(snippet);
        }

        [HttpGet("welcome")]
        // SOURCE: CWE-079
        public async Task HandleGreeting([FromQuery] string untrustedName)
        {
            string html = "<h1>Welcome, " + untrustedName + "</h1>";
            await EmitHtml(html);
        }
    }
}
