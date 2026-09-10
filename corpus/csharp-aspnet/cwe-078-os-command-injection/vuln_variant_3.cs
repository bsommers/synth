using System;
using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe078
{
    [ApiController]
    [Route("api/[controller]")]
    public class BatchController : ControllerBase
    {
        [HttpGet("batch")]
        public void RunBatchCommand([FromQuery] string command)
        {
            string cmdLine = string.Format("/c {0}", command);
            // GOLD: CWE-078
            Process.Start("cmd.exe", cmdLine);
        }
    }
}
