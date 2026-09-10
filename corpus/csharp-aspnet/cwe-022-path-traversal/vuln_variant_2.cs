using System;
using System.IO;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe022
{
    [ApiController]
    [Route("api/[controller]")]
    public class ReportController : ControllerBase
    {
        private readonly string _storageRoot = "/mnt/storage/reports";

        [HttpGet("report")]
        public FileStream OpenReportStream([FromQuery] string reportName)
        {
            string targetPath = _storageRoot + "/" + reportName;
            // GOLD: CWE-022
            return new FileStream(targetPath, FileMode.Open, FileAccess.Read);
        }
    }
}
