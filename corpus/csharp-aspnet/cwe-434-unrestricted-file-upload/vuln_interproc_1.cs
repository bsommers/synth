using System;
using System.IO;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Http;

namespace Synth.Corpus.CsharpAspnet.Cwe434
{
    [ApiController]
    [Route("api/[controller]")]
    public class UploadController : ControllerBase
    {
        private void SaveUploadedFile(string destination, byte[] content)
        {
            // GOLD: CWE-434
            File.WriteAllBytes(destination, content);
        }

        [HttpPost("upload")]
        // SOURCE: CWE-434
        public void HandleFileUpload(IFormFile file)
        {
            byte[] content;
            using (var ms = new MemoryStream())
            {
                file.OpenReadStream().CopyTo(ms);
                content = ms.ToArray();
            }
            string dest = Path.Combine("/var/data/uploads", file.FileName);
            SaveUploadedFile(dest, content);
        }
    }
}
