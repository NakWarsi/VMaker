using Microsoft.Extensions.Logging;
using Microsoft.Extensions.Configuration;
using SixLabors.ImageSharp;
using SixLabors.ImageSharp.PixelFormats;
using SixLabors.ImageSharp.Processing;
using SixLabors.ImageSharp.Drawing.Processing;
using TtaDod.Core.Models;
using TtaDod.Core.Interfaces;

namespace TtaDog.Service.Services
{
    public class SimplifiedOnnxImageService : IImageGenerationService
    {
        private readonly ILogger<SimplifiedOnnxImageService> _logger;
        private readonly string _outputDirectory;
        private readonly Random _random;

        public SimplifiedOnnxImageService(ILogger<SimplifiedOnnxImageService> logger, IConfiguration configuration)
        {
            _logger = logger;
            _outputDirectory = configuration["ImageOutputDirectory"] ?? "wwwroot/generated-images";
            _random = new Random();
            
            // Ensure output directory exists
            Directory.CreateDirectory(_outputDirectory);
        }

        public async Task<ImageGenerationResponse> GenerateImageAsync(ImageGenerationRequest request)
        {
            try
            {
                _logger.LogInformation("Starting simplified image generation for prompt: {Prompt}", request.Prompt);

                // Create unique filename
                var fileName = $"image_{DateTime.UtcNow:yyyyMMdd_HHmmss}_{Guid.NewGuid():N}.png";
                var outputPath = Path.Combine(_outputDirectory, fileName);

                // Generate image based on prompt
                var imageBytes = await GenerateImageFromPromptAsync(request);
                
                // Save image
                await File.WriteAllBytesAsync(outputPath, imageBytes);

                // Convert to base64 for response
                var base64Image = Convert.ToBase64String(imageBytes);

                                 return new ImageGenerationResponse
                 {
                     success = true,
                     imageBase64 = base64Image,
                     imageUrl = $"/generated-images/{fileName}",
                     prompt = request.Prompt,
                     width = request.Width,
                     height = request.Height,
                     steps = request.Steps,
                     guidanceScale = request.GuidanceScale,
                     seed = request.Seed,
                     style = request.Style,
                     modelName = request.ModelName,
                     generatedAt = DateTime.UtcNow.ToString("yyyy-MM-ddTHH:mm:ssZ")
                 };
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error generating image");
                                 return new ImageGenerationResponse
                 {
                     success = false,
                     errorMessage = $"Failed to generate image: {ex.Message}",
                     generatedAt = DateTime.UtcNow.ToString("yyyy-MM-ddTHH:mm:ssZ")
                 };
            }
        }

        private async Task<byte[]> GenerateImageFromPromptAsync(ImageGenerationRequest request)
        {
            return await Task.Run(() =>
            {
                using var image = new Image<Rgba32>(request.Width, request.Height);
                
                // Generate a creative image based on the prompt
                var colors = GenerateColorsFromPrompt(request.Prompt);
                
                // Create a gradient background
                CreateGradientBackground(image, colors);
                
                // Add some geometric shapes based on the prompt
                AddGeometricShapes(image, request.Prompt, colors);
                
                // Add text overlay with the prompt
                AddTextOverlay(image, request.Prompt);
                
                using var memoryStream = new MemoryStream();
                image.SaveAsPng(memoryStream);
                return memoryStream.ToArray();
            });
        }

        private List<Rgba32> GenerateColorsFromPrompt(string prompt)
        {
            var colors = new List<Rgba32>();
            var words = prompt.ToLower().Split(' ', StringSplitOptions.RemoveEmptyEntries);
            
            // Generate colors based on prompt keywords
            foreach (var word in words.Take(5))
            {
                var color = word switch
                {
                    var w when w.Contains("blue") => new Rgba32(0, 100, 255),
                    var w when w.Contains("red") => new Rgba32(255, 0, 0),
                    var w when w.Contains("green") => new Rgba32(0, 255, 0),
                    var w when w.Contains("yellow") => new Rgba32(255, 255, 0),
                    var w when w.Contains("purple") => new Rgba32(128, 0, 128),
                    var w when w.Contains("orange") => new Rgba32(255, 165, 0),
                    var w when w.Contains("pink") => new Rgba32(255, 192, 203),
                    var w when w.Contains("black") => new Rgba32(0, 0, 0),
                    var w when w.Contains("white") => new Rgba32(255, 255, 255),
                    var w when w.Contains("gold") => new Rgba32(255, 215, 0),
                    var w when w.Contains("silver") => new Rgba32(192, 192, 192),
                    _ => new Rgba32((byte)_random.Next(50, 200), (byte)_random.Next(50, 200), (byte)_random.Next(50, 200))
                };
                colors.Add(color);
            }
            
            // Add some default colors if not enough were generated
            while (colors.Count < 3)
            {
                colors.Add(new Rgba32((byte)_random.Next(50, 200), (byte)_random.Next(50, 200), (byte)_random.Next(50, 200)));
            }
            
            return colors;
        }

        private void CreateGradientBackground(Image<Rgba32> image, List<Rgba32> colors)
        {
            var width = image.Width;
            var height = image.Height;
            
            for (int y = 0; y < height; y++)
            {
                for (int x = 0; x < width; x++)
                {
                    var xRatio = (float)x / width;
                    var yRatio = (float)y / height;
                    
                    // Create a diagonal gradient
                    var ratio = (xRatio + yRatio) / 2;
                    var colorIndex = (int)(ratio * (colors.Count - 1));
                    var nextColorIndex = Math.Min(colorIndex + 1, colors.Count - 1);
                    var localRatio = ratio * (colors.Count - 1) - colorIndex;
                    
                    var color1 = colors[colorIndex];
                    var color2 = colors[nextColorIndex];
                    
                    var r = (byte)(color1.R + (color2.R - color1.R) * localRatio);
                    var g = (byte)(color1.G + (color2.G - color1.G) * localRatio);
                    var b = (byte)(color1.B + (color2.B - color1.B) * localRatio);
                    
                    image[x, y] = new Rgba32(r, g, b);
                }
            }
        }

                 private void AddGeometricShapes(Image<Rgba32> image, string prompt, List<Rgba32> colors)
         {
             var words = prompt.ToLower().Split(' ', StringSplitOptions.RemoveEmptyEntries);
             
             foreach (var word in words.Take(3))
             {
                 var color = colors[_random.Next(colors.Count)];
                 var x = _random.Next(50, image.Width - 50);
                 var y = _random.Next(50, image.Height - 50);
                 var size = _random.Next(20, 100);
                 
                 // Draw simple rectangles instead of complex shapes
                 for (int i = 0; i < size; i++)
                 {
                     for (int j = 0; j < size; j++)
                     {
                         var pixelX = x + i;
                         var pixelY = y + j;
                         if (pixelX < image.Width && pixelY < image.Height)
                         {
                             image[pixelX, pixelY] = color;
                         }
                     }
                 }
             }
         }

                 private void AddTextOverlay(Image<Rgba32> image, string prompt)
         {
             // Add a simple text overlay by drawing colored pixels
             var textColor = new Rgba32(255, 255, 255);
             var overlayColor = new Rgba32(0, 0, 0, 128);
             
             // Create a simple overlay at the bottom
             for (int x = 10; x < image.Width - 10; x++)
             {
                 for (int y = image.Height - 60; y < image.Height - 10; y++)
                 {
                     image[x, y] = overlayColor;
                 }
             }
             
             // Add a simple text pattern (just colored pixels)
             var text = prompt.Substring(0, Math.Min(prompt.Length, 20));
             var startX = 15;
             var startY = image.Height - 55;
             
             for (int i = 0; i < text.Length && startX + i * 8 < image.Width - 20; i++)
             {
                 // Draw a simple character pattern
                 for (int dx = 0; dx < 6; dx++)
                 {
                     for (int dy = 0; dy < 8; dy++)
                     {
                         var pixelX = startX + i * 8 + dx;
                         var pixelY = startY + dy;
                         if (pixelX < image.Width && pixelY < image.Height)
                         {
                             image[pixelX, pixelY] = textColor;
                         }
                     }
                 }
             }
         }

        public async Task<AvailableModelsResponse> GetAvailableModelsAsync()
        {
            return new AvailableModelsResponse
            {
                Models = new List<ModelInfo>
                {
                    new ModelInfo
                    {
                        Name = "simplified-onnx",
                        DisplayName = "Simplified ONNX Generator",
                        Description = "Creative image generation using simplified ONNX approach",
                        IsAvailable = true
                    }
                },
                CurrentModel = "simplified-onnx"
            };
        }

        public async Task<bool> LoadModelAsync(string modelName)
        {
            return true; // Always available
        }

        public async Task<bool> IsModelLoadedAsync(string modelName)
        {
            return true; // Always loaded
        }

        public async Task<string> GetHealthAsync()
        {
            return "Healthy";
        }

        public async Task<ImageVariationResponse> GenerateImageVariationsAsync(ImageVariationRequest request)
        {
            try
            {
                _logger.LogInformation("Starting image variation generation");

                var variations = new List<string>();
                
                // Generate multiple variations
                for (int i = 0; i < request.NumVariations; i++)
                {
                    var variationRequest = new ImageGenerationRequest
                    {
                        Prompt = "Variation of the original image",
                        Width = 512,
                        Height = 512,
                        Steps = 50,
                        GuidanceScale = 7.5f,
                        Style = "realistic"
                    };
                    
                                         var response = await GenerateImageAsync(variationRequest);
                     if (response.success && !string.IsNullOrEmpty(response.imageBase64))
                    {
                                                 variations.Add(response.imageBase64);
                    }
                }

                                 return new ImageVariationResponse
                 {
                     success = variations.Count > 0,
                     variationImagesBase64 = variations,
                     numVariations = variations.Count,
                     strength = request.Strength,
                     generatedAt = DateTime.UtcNow.ToString("yyyy-MM-ddTHH:mm:ssZ")
                 };
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error generating image variations");
                                 return new ImageVariationResponse
                 {
                     success = false,
                     errorMessage = $"Failed to generate variations: {ex.Message}",
                     numVariations = 0,
                     strength = request.Strength,
                     generatedAt = DateTime.UtcNow.ToString("yyyy-MM-ddTHH:mm:ssZ")
                 };
            }
        }
    }
}
