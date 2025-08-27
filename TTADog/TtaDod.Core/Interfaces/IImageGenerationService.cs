using TtaDod.Core.Models;

namespace TtaDod.Core.Interfaces
{
    public interface IImageGenerationService
    {
        Task<ImageGenerationResponse> GenerateImageAsync(ImageGenerationRequest request);
        Task<ImageVariationResponse> GenerateImageVariationsAsync(ImageVariationRequest request);
        Task<AvailableModelsResponse> GetAvailableModelsAsync();
        Task<bool> LoadModelAsync(string modelName);
        Task<bool> IsModelLoadedAsync(string modelName);
    }
}
