using Microsoft.Extensions.Logging;
using Microsoft.Extensions.Configuration;
using Microsoft.ML.OnnxRuntime;
using Microsoft.ML.OnnxRuntime.Tensors;
using SixLabors.ImageSharp;
using SixLabors.ImageSharp.PixelFormats;
using SixLabors.ImageSharp.Processing;
using TtaDod.Core.Models;
using TtaDod.Core.Interfaces;

namespace TtaDog.Service.Services
{
    public class OnnxImageGenerationService : IImageGenerationService
    {
        private readonly ILogger<OnnxImageGenerationService> _logger;
        private readonly string _modelPath;
        private readonly string _outputDirectory;
        private readonly InferenceSession _session;
        private readonly object _sessionLock = new object();

        public OnnxImageGenerationService(ILogger<OnnxImageGenerationService> logger, IConfiguration configuration)
        {
            _logger = logger;
            _modelPath = configuration["OnnxModelPath"] ?? "Models/stable-diffusion-v1-5.onnx";
            _outputDirectory = configuration["ImageOutputDirectory"] ?? "wwwroot/generated-images";
            
            // Ensure output directory exists
            Directory.CreateDirectory(_outputDirectory);
            
            // Initialize ONNX session
            try
            {
                var options = new SessionOptions();
                // Try to use GPU if available
                try
                {
                    options.AppendExecutionProvider_CUDA();
                    _logger.LogInformation("CUDA execution provider enabled");
                }
                catch
                {
                    _logger.LogInformation("CUDA not available, using CPU");
                }
                
                _session = new InferenceSession(_modelPath, options);
                _logger.LogInformation("ONNX model loaded successfully: {ModelPath}", _modelPath);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Failed to load ONNX model: {ModelPath}", _modelPath);
                throw;
            }
        }

        public async Task<ImageGenerationResponse> GenerateImageAsync(ImageGenerationRequest request)
        {
            try
            {
                _logger.LogInformation("Starting ONNX image generation for prompt: {Prompt}", request.Prompt);

                // Create unique filename
                var fileName = $"image_{DateTime.UtcNow:yyyyMMdd_HHmmss}_{Guid.NewGuid():N}.png";
                var outputPath = Path.Combine(_outputDirectory, fileName);

                // Generate image using ONNX
                var imageBytes = await GenerateImageWithOnnxAsync(request);
                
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
                _logger.LogError(ex, "Error generating image with ONNX");
                                 return new ImageGenerationResponse
                 {
                     success = false,
                     errorMessage = $"Failed to generate image: {ex.Message}",
                     generatedAt = DateTime.UtcNow.ToString("yyyy-MM-ddTHH:mm:ssZ")
                 };
            }
        }

        private async Task<byte[]> GenerateImageWithOnnxAsync(ImageGenerationRequest request)
        {
            return await Task.Run(() =>
            {
                lock (_sessionLock)
                {
                    // Prepare input tensors for Stable Diffusion
                    var inputTensor = PrepareInputTensor(request);
                    
                    // Run inference
                    var inputs = new List<NamedOnnxValue>
                    {
                        NamedOnnxValue.CreateFromTensor("input", inputTensor)
                    };

                    using var results = _session.Run(inputs);
                    
                    // Get output tensor
                    var outputTensor = results.First().AsTensor<float>();
                    
                    // Convert tensor to image
                    return ConvertTensorToImage(outputTensor, request.Width, request.Height);
                }
            });
        }

        private DenseTensor<float> PrepareInputTensor(ImageGenerationRequest request)
        {
            // This is a simplified version - you'll need to implement proper tokenization
            // and text encoding for the actual Stable Diffusion model
            
            // For now, we'll create a placeholder tensor
            // In a real implementation, you'd need to:
            // 1. Tokenize the prompt using the model's tokenizer
            // 2. Create the proper input tensor structure
            // 3. Handle the latent space properly
            
            var tensorShape = new int[] { 1, 77, 768 }; // Example shape for text encoder
            var tensorData = new float[tensorShape[0] * tensorShape[1] * tensorShape[2]];
            
            // Fill with placeholder data (in real implementation, this would be tokenized text)
            for (int i = 0; i < tensorData.Length; i++)
            {
                tensorData[i] = 0.0f;
            }
            
            return new DenseTensor<float>(tensorData, tensorShape);
        }

        private byte[] ConvertTensorToImage(Tensor<float> tensor, int width, int height)
        {
            // Convert the output tensor to an image
            // This is a simplified version - you'll need to implement proper denoising
            // and image reconstruction for Stable Diffusion
            
            using var image = new Image<Rgba32>(width, height);
            
            // Fill with a placeholder gradient (in real implementation, this would be the generated image)
            for (int y = 0; y < height; y++)
            {
                for (int x = 0; x < width; x++)
                {
                    var r = (byte)((float)x / width * 255);
                    var g = (byte)((float)y / height * 255);
                    var b = (byte)(128);
                    image[x, y] = new Rgba32(r, g, b);
                }
            }
            
            using var memoryStream = new MemoryStream();
            image.SaveAsPng(memoryStream);
            return memoryStream.ToArray();
        }

        public async Task<AvailableModelsResponse> GetAvailableModelsAsync()
        {
            return new AvailableModelsResponse
            {
                Models = new List<ModelInfo>
                {
                    new ModelInfo
                    {
                        Name = "stable-diffusion-v1-5",
                        DisplayName = "Stable Diffusion v1.5 (ONNX)",
                        Description = "High-quality image generation using ONNX Runtime",
                        IsAvailable = true
                    }
                },
                CurrentModel = "stable-diffusion-v1-5"
            };
        }

        public async Task<bool> LoadModelAsync(string modelName)
        {
            // Model is already loaded in constructor
            return true;
        }

        public async Task<bool> IsModelLoadedAsync(string modelName)
        {
            return _session != null;
        }

        public async Task<string> GetHealthAsync()
        {
            return _session != null ? "Healthy" : "Unhealthy";
        }

        public void Dispose()
        {
            _session?.Dispose();
        }

        public async Task<ImageVariationResponse> GenerateImageVariationsAsync(ImageVariationRequest request)
        {
            try
            {
                _logger.LogInformation("Starting ONNX image variation generation");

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
                _logger.LogError(ex, "Error generating image variations with ONNX");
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
