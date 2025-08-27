using Microsoft.AspNetCore.Mvc;
using TtaDod.Core.Interfaces;
using TtaDod.Core.Models;

namespace TTADog.API.Controllers
{
    [ApiController]
    [Route("api/[controller]")]
    public class ImageGenerationController : ControllerBase
    {
        private readonly IImageGenerationService _imageGenerationService;
        private readonly ILogger<ImageGenerationController> _logger;

        public ImageGenerationController(IImageGenerationService imageGenerationService, ILogger<ImageGenerationController> logger)
        {
            _imageGenerationService = imageGenerationService;
            _logger = logger;
        }

        [HttpPost("generate")]
        public async Task<ActionResult<ImageGenerationResponse>> GenerateImage([FromBody] ImageGenerationRequest request)
        {
            try
            {
                if (!ModelState.IsValid)
                {
                    return BadRequest(ModelState);
                }

                _logger.LogInformation("Received image generation request for prompt: {Prompt}", request.Prompt);

                var response = await _imageGenerationService.GenerateImageAsync(request);

                if (response.Success)
                {
                    return Ok(response);
                }
                else
                {
                    return BadRequest(response);
                }
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error in GenerateImage endpoint");
                return StatusCode(500, new ImageGenerationResponse
                {
                    Success = false,
                    ErrorMessage = "Internal server error occurred while generating image"
                });
            }
        }

        [HttpPost("variations")]
        public async Task<ActionResult<ImageVariationResponse>> GenerateVariations([FromBody] ImageVariationRequest request)
        {
            try
            {
                if (!ModelState.IsValid)
                {
                    return BadRequest(ModelState);
                }

                _logger.LogInformation("Received image variation request for {NumVariations} variations", request.NumVariations);

                var response = await _imageGenerationService.GenerateImageVariationsAsync(request);

                if (response.Success)
                {
                    return Ok(response);
                }
                else
                {
                    return BadRequest(response);
                }
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error in GenerateVariations endpoint");
                return StatusCode(500, new ImageVariationResponse
                {
                    Success = false,
                    ErrorMessage = "Internal server error occurred while generating variations"
                });
            }
        }

        [HttpGet("models")]
        public async Task<ActionResult<AvailableModelsResponse>> GetAvailableModels()
        {
            try
            {
                var response = await _imageGenerationService.GetAvailableModelsAsync();
                return Ok(response);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error getting available models");
                return StatusCode(500, new AvailableModelsResponse
                {
                    Models = new List<ModelInfo>()
                });
            }
        }

        [HttpPost("models/{modelName}/load")]
        public async Task<ActionResult<bool>> LoadModel(string modelName)
        {
            try
            {
                var success = await _imageGenerationService.LoadModelAsync(modelName);
                return Ok(success);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error loading model: {ModelName}", modelName);
                return StatusCode(500, false);
            }
        }

        [HttpGet("models/{modelName}/status")]
        public async Task<ActionResult<bool>> IsModelLoaded(string modelName)
        {
            try
            {
                var isLoaded = await _imageGenerationService.IsModelLoadedAsync(modelName);
                return Ok(isLoaded);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error checking model status: {ModelName}", modelName);
                return StatusCode(500, false);
            }
        }

        [HttpGet("health")]
        public ActionResult<string> Health()
        {
            return Ok("Image Generation API is running");
        }
    }
}
