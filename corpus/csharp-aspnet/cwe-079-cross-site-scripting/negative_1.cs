using System;
using System.Threading.Tasks;
using System.Text.Encodings.Web;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe079
{
    [ApiController]
    [Route("api/[controller]")]
    public class SafeGreetingController : ControllerBase
    {
        [HttpGet("greet-safe")]
        public async Task RenderGreetingSafe([FromQuery] string name)
        {
            string encodedName = HtmlEncoder.Default.Encode(name);
            string html = "<div>Hello, " + encodedName + "</div>";
            await Response.WriteAsync(html);
        }
    }
}
