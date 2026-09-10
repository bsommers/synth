using System;
using System.IO;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe022
{
    [ApiController]
    [Route("api/[controller]")]
    public class FileController : ControllerBase
    {
        private readonly string _baseDir = "/var/app/data";

        [HttpGet("file")]
        public string ReadUserFile([FromQuery] string filename)
        {
            string fullPath = Path.Combine(_baseDir, filename);
            // GOLD: CWE-022
            return File.ReadAllText(fullPath);
        }
    }
}
