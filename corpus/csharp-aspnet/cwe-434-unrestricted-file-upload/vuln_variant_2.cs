using System;
using System.IO;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Http;

namespace Synth.Corpus.CsharpAspnet.Cwe434
{
    [ApiController]
    [Route("api/[controller]")]
    public class AttachmentController : ControllerBase
    {
        [HttpPost("attachment")]
        public void ProcessUploadedAttachment(IFormFile file)
        {
            string target = "/var/www/attachments/" + file.FileName;
            // GOLD: CWE-434
            using (var fs = new FileStream(target, FileMode.Create))
            {
                file.CopyTo(fs);
            }
        }
    }
}
