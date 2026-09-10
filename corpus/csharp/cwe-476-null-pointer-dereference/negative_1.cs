using System;

namespace Synth.Corpus.Csharp.Cwe476
{
    public class UserRecord
    {
        public string Name { get; set; }
    }

    public class Negative1
    {
        public int GetUserNameLengthSafe(string userId)
        {
            UserRecord record = FindUser(userId);
            if (record == null || record.Name == null)
            {
                return 0;
            }
            return record.Name.Length;
        }

        private UserRecord FindUser(string id) => null;
    }
}
