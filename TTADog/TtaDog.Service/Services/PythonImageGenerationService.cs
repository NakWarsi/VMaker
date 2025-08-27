using System.Diagnostics;
using System.Text;
using System.Text.Json;
using Microsoft.Extensions.Logging;
using Microsoft.Extensions.Configuration;
using TtaDod.Core.Interfaces;
using TtaDod.Core.Models;

namespace TtaDog.Service.Services
{
    public class PythonImageGenerationService : IImageGenerationService
    {
        private readonly ILogger<PythonImageGenerationService> _logger;
        private readonly string _pythonScriptPath;
        private readonly string _outputDirectory;

        public PythonImageGenerationService(ILogger<PythonImageGenerationService> logger, IConfiguration configuration)
        {
            _logger = logger;
            _pythonScriptPath = configuration["PythonScriptPath"] ?? "../TextToImageDog/text_to_image.py";
            _outputDirectory = configuration["ImageOutputDirectory"] ?? "wwwroot/generated-images";
            
            // Ensure output directory exists
            Directory.CreateDirectory(_outputDirectory);
        }

        public async Task<ImageGenerationResponse> GenerateImageAsync(ImageGenerationRequest request)
        {
            try
            {
                _logger.LogInformation("Starting image generation for prompt: {Prompt}", request.Prompt);

                // Create unique filename
                var fileName = $"image_{DateTime.UtcNow:yyyyMMdd_HHmmss}_{Guid.NewGuid():N}.png";
                var outputPath = Path.Combine(_outputDirectory, fileName);

                // Build Python script arguments
                var arguments = new List<string>
                {
                    _pythonScriptPath,
                    "--prompt", request.Prompt,
                    "--output", outputPath,
                    "--width", request.Width.ToString(),
                    "--height", request.Height.ToString(),
                    "--steps", request.Steps.ToString(),
                    "--guidance", request.GuidanceScale.ToString("F1")
                };

                if (request.Seed.HasValue)
                {
                    arguments.Add("--seed");
                    arguments.Add(request.Seed.Value.ToString());
                }

                if (!string.IsNullOrEmpty(request.Style) && request.Style != "realistic")
                {
                    arguments.Add("--style");
                    arguments.Add(request.Style);
                }

                // Execute Python script
                var result = await ExecutePythonScriptAsync(arguments.ToArray());

                if (result.Success && File.Exists(outputPath))
                {
                    // Convert image to base64
                    var imageBase64 = await ConvertImageToBase64Async(outputPath);
                    
                    return new ImageGenerationResponse
                    {
                        Success = true,
                        ImageBase64 = imageBase64,
                        ImageUrl = $"/generated-images/{fileName}",
                        Prompt = request.Prompt,
                        Width = request.Width,
                        Height = request.Height,
                        Steps = request.Steps,
                        GuidanceScale = request.GuidanceScale,
                        Seed = request.Seed,
                        Style = request.Style,
                        ModelName = request.ModelName
                    };
                }
                else
                {
                    return new ImageGenerationResponse
                    {
                        Success = false,
                        ErrorMessage = result.ErrorMessage ?? "Failed to generate image"
                    };
                }
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error generating image");
                return new ImageGenerationResponse
                {
                    Success = false,
                    ErrorMessage = $"Error generating image: {ex.Message}"
                };
            }
        }

        public async Task<ImageVariationResponse> GenerateImageVariationsAsync(ImageVariationRequest request)
        {
            try
            {
                _logger.LogInformation("Starting image variation generation");

                // Save base image temporarily
                var baseImagePath = Path.Combine(_outputDirectory, $"base_{DateTime.UtcNow:yyyyMMdd_HHmmss}_{Guid.NewGuid():N}.png");
                await File.WriteAllBytesAsync(baseImagePath, Convert.FromBase64String(request.BaseImageBase64));

                // Create variations directory
                var variationsDir = Path.Combine(_outputDirectory, $"variations_{DateTime.UtcNow:yyyyMMdd_HHmmss}_{Guid.NewGuid():N}");
                Directory.CreateDirectory(variationsDir);

                // Build Python script arguments for variations
                var arguments = new[]
                {
                    _pythonScriptPath,
                    "--variations",
                    "--input", baseImagePath,
                    "--output-dir", variationsDir,
                    "--num-variations", request.NumVariations.ToString(),
                    "--strength", request.Strength.ToString("F1")
                };

                // Execute Python script
                var result = await ExecutePythonScriptAsync(arguments);

                if (result.Success)
                {
                    // Read generated variations
                    var variationImages = new List<string>();
                    var variationFiles = Directory.GetFiles(variationsDir, "*.png");

                    foreach (var file in variationFiles)
                    {
                        var base64 = await ConvertImageToBase64Async(file);
                        variationImages.Add(base64);
                    }

                    // Clean up temporary files
                    File.Delete(baseImagePath);
                    Directory.Delete(variationsDir, true);

                    return new ImageVariationResponse
                    {
                        Success = true,
                        VariationImagesBase64 = variationImages,
                        NumVariations = request.NumVariations,
                        Strength = request.Strength,
                        ModelName = request.ModelName
                    };
                }
                else
                {
                    return new ImageVariationResponse
                    {
                        Success = false,
                        ErrorMessage = result.ErrorMessage ?? "Failed to generate variations"
                    };
                }
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error generating image variations");
                return new ImageVariationResponse
                {
                    Success = false,
                    ErrorMessage = $"Error generating variations: {ex.Message}"
                };
            }
        }

        public Task<AvailableModelsResponse> GetAvailableModelsAsync()
        {
            var models = new List<ModelInfo>
            {
                new ModelInfo
                {
                    Name = "runwayml/stable-diffusion-v1-5",
                    DisplayName = "Stable Diffusion v1.5",
                    Description = "High-quality image generation model",
                    IsAvailable = true
                },
                new ModelInfo
                {
                    Name = "stabilityai/stable-diffusion-2-1",
                    DisplayName = "Stable Diffusion v2.1",
                    Description = "Improved version with better quality",
                    IsAvailable = true
                },
                new ModelInfo
                {
                    Name = "CompVis/stable-diffusion-v1-4",
                    DisplayName = "Stable Diffusion v1.4",
                    Description = "Original stable diffusion model",
                    IsAvailable = true
                }
            };

            return Task.FromResult(new AvailableModelsResponse
            {
                Models = models,
                CurrentModel = "runwayml/stable-diffusion-v1-5"
            });
        }

        public Task<bool> LoadModelAsync(string modelName)
        {
            try
            {
                // For now, we'll assume the model is available
                // In a real implementation, you might want to check if the model is downloaded
                return Task.FromResult(true);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error loading model: {ModelName}", modelName);
                return Task.FromResult(false);
            }
        }

        public Task<bool> IsModelLoadedAsync(string modelName)
        {
            // For simplicity, we'll assume models are always available
            return Task.FromResult(true);
        }

        private async Task<(bool Success, string? ErrorMessage)> ExecutePythonScriptAsync(string[] arguments)
        {
            try
            {
                var startInfo = new ProcessStartInfo
                {
                    FileName = "python",
                    Arguments = string.Join(" ", arguments),
                    RedirectStandardOutput = true,
                    RedirectStandardError = true,
                    UseShellExecute = false,
                    CreateNoWindow = true
                };

                using var process = new Process { StartInfo = startInfo };
                var output = new StringBuilder();
                var error = new StringBuilder();

                process.OutputDataReceived += (sender, e) =>
                {
                    if (e.Data != null)
                        output.AppendLine(e.Data);
                };

                process.ErrorDataReceived += (sender, e) =>
                {
                    if (e.Data != null)
                        error.AppendLine(e.Data);
                };

                process.Start();
                process.BeginOutputReadLine();
                process.BeginErrorReadLine();

                await process.WaitForExitAsync();

                if (process.ExitCode == 0)
                {
                    _logger.LogInformation("Python script executed successfully");
                    return (true, null);
                }
                else
                {
                    var errorMessage = error.ToString();
                    _logger.LogError("Python script failed with exit code {ExitCode}: {Error}", process.ExitCode, errorMessage);
                    return (false, errorMessage);
                }
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error executing Python script");
                return (false, ex.Message);
            }
        }

        private async Task<string> ConvertImageToBase64Async(string imagePath)
        {
            var imageBytes = await File.ReadAllBytesAsync(imagePath);
            return Convert.ToBase64String(imageBytes);
        }
    }
}
