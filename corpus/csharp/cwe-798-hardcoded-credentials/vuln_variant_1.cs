using System;

namespace Synth.Corpus.Csharp.Cwe798
{
    public class VulnVariant1
    {
        // GOLD: CWE-798
        private const string DatabasePassword = "super_secret_db_password_12345!";

        public string GetConnectionString()
        {
            return "Server=db.example.com;Database=prod;User=admin;Password=" + DatabasePassword;
        }
    }
}
