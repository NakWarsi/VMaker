export interface ImageGenerationRequest {
  prompt: string;
  width: number;
  height: number;
  steps: number;
  guidanceScale: number;
  seed?: number;
  style: string;
  modelName: string;
}

export interface ImageGenerationResponse {
  success: boolean;
  imageUrl?: string;
  imageBase64?: string;
  errorMessage?: string;
  prompt?: string;
  width: number;
  height: number;
  steps: number;
  guidanceScale: number;
  seed?: number;
  style?: string;
  modelName?: string;
  generatedAt: string;
}

export interface ImageVariationRequest {
  baseImageBase64: string;
  numVariations: number;
  strength: number;
  modelName: string;
}

export interface ImageVariationResponse {
  success: boolean;
  variationImagesBase64?: string[];
  errorMessage?: string;
  numVariations: number;
  strength: number;
  modelName?: string;
  generatedAt: string;
}

export interface ModelInfo {
  name: string;
  displayName: string;
  description: string;
  isAvailable: boolean;
  errorMessage?: string;
}

export interface AvailableModelsResponse {
  models: ModelInfo[];
  currentModel?: string;
}
