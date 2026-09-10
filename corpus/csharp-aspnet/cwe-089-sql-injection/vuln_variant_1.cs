using System;
using System.Data.SqlClient;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe089
{
    [ApiController]
    [Route("api/[controller]")]
    public class UserController : ControllerBase
    {
        [HttpGet("user")]
        public void GetUser([FromQuery] string userInput)
        {
            var conn = new SqlConnection("Server=.;Database=AppDb;Integrated Security=true;");
            string sql = "SELECT * FROM users WHERE username = '" + userInput + "'";
            // GOLD: CWE-089
            var cmd = new SqlCommand(sql, conn);
            cmd.ExecuteReader();
        }
    }
}
