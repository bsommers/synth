using System;
using System.Threading.Tasks;
using System.Text.Encodings.Web;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe079
{
    [ApiController]
    [Route("api/[controller]")]
    public class SafeWelcomeController : ControllerBase
    {
        private async Task EmitSafeHtml(string safeSnippet)
        {
            await Response.WriteAsync(safeSnippet);
        }

        [HttpGet("welcome-safe")]
        public async Task HandleGreeting([FromQuery] string untrustedName)
        {
            string encoded = HtmlEncoder.Default.Encode(untrustedName);
            string html = "<h1>Welcome, " + encoded + "</h1>";
            await EmitSafeHtml(html);
        }
    }
}
