namespace TtaDod.Core.Models
{
    public class ImageGenerationResponse
    {
        public bool success { get; set; }
        public string? imageUrl { get; set; }
        public string? imageBase64 { get; set; }
        public string? errorMessage { get; set; }
        public string? prompt { get; set; }
        public int width { get; set; }
        public int height { get; set; }
        public int steps { get; set; }
        public float guidanceScale { get; set; }
        public int? seed { get; set; }
        public string? style { get; set; }
        public string? modelName { get; set; }
        public string generatedAt { get; set; } = DateTime.UtcNow.ToString("yyyy-MM-ddTHH:mm:ssZ");
    }
}
