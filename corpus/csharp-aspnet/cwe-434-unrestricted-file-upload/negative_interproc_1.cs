using System;
using System.IO;
using System.Collections.Generic;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Http;

namespace Synth.Corpus.CsharpAspnet.Cwe434
{
    [ApiController]
    [Route("api/[controller]")]
    public class SafeUploadController : ControllerBase
    {
        private static readonly HashSet<string> AllowedExtensions = new HashSet<string>(StringComparer.OrdinalIgnoreCase)
        {
            ".png", ".jpg"
        };

        private void SaveUploadedFile(string destination, byte[] content)
        {
            File.WriteAllBytes(destination, content);
        }

        [HttpPost("upload-safe")]
        public void HandleFileUpload(IFormFile file)
        {
            string ext = Path.GetExtension(file.FileName);
            if (AllowedExtensions.Contains(ext))
            {
                byte[] content;
                using (var ms = new MemoryStream())
                {
                    file.OpenReadStream().CopyTo(ms);
                    content = ms.ToArray();
                }
                string safeName = Guid.NewGuid().ToString("N") + ext;
                string dest = Path.Combine("/var/data/uploads", safeName);
                SaveUploadedFile(dest, content);
            }
        }
    }
}
