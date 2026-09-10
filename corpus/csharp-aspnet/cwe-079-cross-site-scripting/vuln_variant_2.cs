using System;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe079
{
    [ApiController]
    [Route("api/[controller]")]
    public class ProfileController : ControllerBase
    {
        [HttpGet("profile")]
        public async Task RenderUserProfile([FromQuery] string bio)
        {
            string output = string.Format("<span class='bio'>{0}</span>", bio);
            // GOLD: CWE-079
            await Response.WriteAsync(output);
        }
    }
}
