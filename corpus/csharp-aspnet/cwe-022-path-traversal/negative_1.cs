using System;
using System.IO;
using System.Collections.Generic;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe022
{
    [ApiController]
    [Route("api/[controller]")]
    public class SafeFileController : ControllerBase
    {
        private readonly string _baseDir = "/var/app/data";
        private readonly HashSet<string> _allowedFiles = new HashSet<string>
        {
            "terms.txt",
            "privacy.txt",
            "about.txt"
        };

        [HttpGet("file-safe")]
        public string ReadUserFile([FromQuery] string filename)
        {
            if (!_allowedFiles.Contains(filename))
            {
                throw new ArgumentException("Unauthorized file request");
            }
            string path = Path.Combine(_baseDir, filename);
            return File.ReadAllText(path);
        }
    }
}
