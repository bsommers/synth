using System;
using System.Data.SqlClient;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe089
{
    [ApiController]
    [Route("api/[controller]")]
    public class SearchController : ControllerBase
    {
        [HttpGet("search")]
        public void SearchUser([FromQuery] string role)
        {
            var conn = new SqlConnection("Server=.;Database=AppDb;Integrated Security=true;");
            string query = string.Format("SELECT id, name FROM accounts WHERE role = '{0}'", role);
            // GOLD: CWE-089
            var cmd = new SqlCommand(query, conn);
            cmd.ExecuteScalar();
        }
    }
}
