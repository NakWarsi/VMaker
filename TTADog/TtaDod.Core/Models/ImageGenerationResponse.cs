namespace TtaDod.Core.Models
{
    public class ImageGenerationResponse
    {
        public bool Success { get; set; }
        public string? ImageUrl { get; set; }
        public string? ImageBase64 { get; set; }
        public string? ErrorMessage { get; set; }
        public string? Prompt { get; set; }
        public int Width { get; set; }
        public int Height { get; set; }
        public int Steps { get; set; }
        public float GuidanceScale { get; set; }
        public int? Seed { get; set; }
        public string? Style { get; set; }
        public string? ModelName { get; set; }
        public DateTime GeneratedAt { get; set; } = DateTime.UtcNow;
    }
}
