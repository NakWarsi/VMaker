using System.ComponentModel.DataAnnotations;

namespace TtaDod.Core.Models
{
    public class ImageGenerationRequest
    {
        [Required]
        [StringLength(1000, MinimumLength = 1, ErrorMessage = "Prompt must be between 1 and 1000 characters")]
        public string Prompt { get; set; } = string.Empty;

        [Range(256, 1024, ErrorMessage = "Width must be between 256 and 1024")]
        public int Width { get; set; } = 512;

        [Range(256, 1024, ErrorMessage = "Height must be between 256 and 1024")]
        public int Height { get; set; } = 512;

        [Range(10, 100, ErrorMessage = "Steps must be between 10 and 100")]
        public int Steps { get; set; } = 50;

        [Range(1.0, 20.0, ErrorMessage = "Guidance scale must be between 1.0 and 20.0")]
        public float GuidanceScale { get; set; } = 7.5f;

        public int? Seed { get; set; }

        public string Style { get; set; } = "realistic";

        public string ModelName { get; set; } = "runwayml/stable-diffusion-v1-5";
    }
}
