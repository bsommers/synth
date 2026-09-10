using System;
using System.Text;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe079
{
    [ApiController]
    [Route("api/[controller]")]
    public class CommentController : ControllerBase
    {
        [HttpGet("comment")]
        public async Task RenderComment([FromQuery] string commentText)
        {
            var sb = new StringBuilder();
            sb.Append("<div class='comment'>");
            sb.Append(commentText);
            sb.Append("</div>");
            // GOLD: CWE-079
            await Response.WriteAsync(sb.ToString());
        }
    }
}
