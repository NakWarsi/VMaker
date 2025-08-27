using System.ComponentModel.DataAnnotations;

namespace TtaDod.Core.Models
{
    public class ImageVariationRequest
    {
        [Required]
        public string BaseImageBase64 { get; set; } = string.Empty;

        [Range(1, 10, ErrorMessage = "Number of variations must be between 1 and 10")]
        public int NumVariations { get; set; } = 4;

        [Range(0.1, 1.0, ErrorMessage = "Strength must be between 0.1 and 1.0")]
        public float Strength { get; set; } = 0.8f;

        public string ModelName { get; set; } = "runwayml/stable-diffusion-v1-5";
    }
}
