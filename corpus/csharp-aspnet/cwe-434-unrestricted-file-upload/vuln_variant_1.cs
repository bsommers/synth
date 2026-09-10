using System;
using System.IO;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Http;

namespace Synth.Corpus.CsharpAspnet.Cwe434
{
    [ApiController]
    [Route("api/[controller]")]
    public class AvatarController : ControllerBase
    {
        [HttpPost("avatar")]
        public void UploadAvatar(IFormFile file)
        {
            string savePath = Path.Combine("/var/www/uploads", file.FileName);
            // GOLD: CWE-434
            using (var fs = new FileStream(savePath, FileMode.Create))
            {
                file.CopyTo(fs);
            }
        }
    }
}
