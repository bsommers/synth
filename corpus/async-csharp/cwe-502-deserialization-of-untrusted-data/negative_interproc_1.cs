using System;
using System.IO;
using System.Text.Json;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe502
{
    public class AccountRecord
    {
        public string AccountId { get; set; }
        public decimal Balance { get; set; }
    }

    public class NegativeInterproc1
    {
        private async Task<AccountRecord> ParseRecordAsync(Stream stream)
        {
            return await JsonSerializer.DeserializeAsync<AccountRecord>(stream);
        }

        public async Task<AccountRecord> IngestSafeStateAsync(byte[] safeBytes)
        {
            using (var ms = new MemoryStream(safeBytes))
            {
                return await ParseRecordAsync(ms);
            }
        }
    }
}
