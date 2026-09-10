using System;
using System.IO;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe022
{
    [ApiController]
    [Route("api/[controller]")]
    public class SafeDownloadController : ControllerBase
    {
        private readonly string _baseDir = "/var/data/exports";

        private string ReadFromDisk(string safePath)
        {
            return File.ReadAllText(safePath);
        }

        [HttpGet("download-safe")]
        public string HandleFileDownload([FromQuery] string rawFilename)
        {
            string cleanName = Path.GetFileName(rawFilename);
            string fullPath = Path.GetFullPath(Path.Combine(_baseDir, cleanName));
            if (!fullPath.StartsWith(Path.GetFullPath(_baseDir), StringComparison.OrdinalIgnoreCase))
            {
                throw new ArgumentException("Invalid path");
            }
            return ReadFromDisk(fullPath);
        }
    }
}
