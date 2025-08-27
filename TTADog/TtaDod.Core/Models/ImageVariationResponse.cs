namespace TtaDod.Core.Models
{
    public class ImageVariationResponse
    {
        public bool success { get; set; }
        public List<string>? variationImagesBase64 { get; set; }
        public string? errorMessage { get; set; }
        public int numVariations { get; set; }
        public float strength { get; set; }
        public string? modelName { get; set; }
        public string generatedAt { get; set; } = DateTime.UtcNow.ToString("yyyy-MM-ddTHH:mm:ssZ");
    }
}
