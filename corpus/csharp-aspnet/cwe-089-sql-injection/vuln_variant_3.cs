using System;
using System.Text;
using System.Data.SqlClient;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe089
{
    [ApiController]
    [Route("api/[controller]")]
    public class FilterController : ControllerBase
    {
        [HttpGet("filter")]
        public void FilterRecords([FromQuery] string category)
        {
            var conn = new SqlConnection("Server=.;Database=AppDb;Integrated Security=true;");
            var sb = new StringBuilder();
            sb.Append("SELECT * FROM inventory WHERE category = '");
            sb.Append(category);
            sb.Append("'");
            // GOLD: CWE-089
            var cmd = new SqlCommand(sb.ToString(), conn);
            cmd.ExecuteReader();
        }
    }
}
