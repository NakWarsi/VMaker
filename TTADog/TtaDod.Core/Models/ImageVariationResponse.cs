namespace TtaDod.Core.Models
{
    public class ImageVariationResponse
    {
        public bool Success { get; set; }
        public List<string>? VariationImagesBase64 { get; set; }
        public string? ErrorMessage { get; set; }
        public int NumVariations { get; set; }
        public float Strength { get; set; }
        public string? ModelName { get; set; }
        public DateTime GeneratedAt { get; set; } = DateTime.UtcNow;
    }
}
