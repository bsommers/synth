using System;
using System.IO;
using System.Collections.Generic;

namespace Synth.Corpus.Csharp.Cwe022
{
    public class Negative1
    {
        private readonly string _baseDir = "/var/app/data";
        private readonly HashSet<string> _allowedFiles = new HashSet<string>
        {
            "terms.txt",
            "privacy.txt",
            "about.txt"
        };

        public string ReadUserFile(string filename)
        {
            if (!_allowedFiles.Contains(filename))
            {
                throw new ArgumentException("Unauthorized file request");
            }
            string path = Path.Combine(_baseDir, filename);
            return File.ReadAllText(path);
        }
    }
}
