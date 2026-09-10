using System;
using System.IO;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe022
{
    [ApiController]
    [Route("api/[controller]")]
    public class DownloadController : ControllerBase
    {
        private string ReadFromDisk(string resolvedPath)
        {
            // GOLD: CWE-022
            return File.ReadAllText(resolvedPath);
        }

        // SOURCE: CWE-022
        [HttpGet("download")]
        public string HandleFileDownload([FromQuery] string rawFilename)
        {
            string path = Path.Combine("/var/data/exports", rawFilename);
            return ReadFromDisk(path);
        }
    }
}
