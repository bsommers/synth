using System;
using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe078
{
    [ApiController]
    [Route("api/[controller]")]
    public class ScriptController : ControllerBase
    {
        [HttpGet("run-script")]
        public void ExecuteUserScript([FromQuery] string scriptPath)
        {
            // GOLD: CWE-078
            Process.Start("/bin/sh", "-c " + scriptPath);
        }
    }
}
