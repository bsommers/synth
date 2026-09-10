using System;

namespace Synth.Corpus.Csharp.Cwe798
{
    public class Negative1
    {
        public string GetConnectionStringSafe()
        {
            string dbPassword = Environment.GetEnvironmentVariable("DB_PASSWORD");
            if (string.IsNullOrEmpty(dbPassword))
            {
                throw new InvalidOperationException("DB_PASSWORD environment variable is not configured");
            }
            return "Server=db.example.com;Database=prod;User=admin;Password=" + dbPassword;
        }
    }
}
