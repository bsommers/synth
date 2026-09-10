using System;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe079
{
    [ApiController]
    [Route("api/[controller]")]
    public class GreetingController : ControllerBase
    {
        [HttpGet("greet")]
        public async Task RenderGreeting([FromQuery] string name)
        {
            string html = "<div>Hello, " + name + "</div>";
            // GOLD: CWE-079
            await Response.WriteAsync(html);
        }
    }
}
