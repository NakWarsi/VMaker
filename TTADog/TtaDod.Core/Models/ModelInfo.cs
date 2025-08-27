namespace TtaDod.Core.Models
{
    public class ModelInfo
    {
        public string Name { get; set; } = string.Empty;
        public string DisplayName { get; set; } = string.Empty;
        public string Description { get; set; } = string.Empty;
        public bool IsAvailable { get; set; }
        public string? ErrorMessage { get; set; }
    }

    public class AvailableModelsResponse
    {
        public List<ModelInfo> Models { get; set; } = new();
        public string? CurrentModel { get; set; }
    }
}
