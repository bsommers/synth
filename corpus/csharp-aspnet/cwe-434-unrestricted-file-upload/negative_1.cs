using System;
using System.IO;
using System.Collections.Generic;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Http;

namespace Synth.Corpus.CsharpAspnet.Cwe434
{
    [ApiController]
    [Route("api/[controller]")]
    public class SafeAvatarController : ControllerBase
    {
        private static readonly HashSet<string> AllowedExtensions = new HashSet<string>(StringComparer.OrdinalIgnoreCase)
        {
            ".jpg", ".jpeg", ".png", ".pdf"
        };

        [HttpPost("avatar-safe")]
        public void UploadAvatarSafe(IFormFile file)
        {
            string ext = Path.GetExtension(file.FileName);
            if (!AllowedExtensions.Contains(ext))
            {
                throw new InvalidOperationException("Disallowed file type");
            }
            string safeName = Guid.NewGuid().ToString("N") + ext;
            string savePath = Path.Combine("/var/www/uploads", safeName);
            using (var fs = new FileStream(savePath, FileMode.Create))
            {
                file.CopyTo(fs);
            }
        }
    }
}
