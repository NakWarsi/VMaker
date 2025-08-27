import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../environments/environment';
import {
  ImageGenerationRequest,
  ImageGenerationResponse,
  ImageVariationRequest,
  ImageVariationResponse,
  AvailableModelsResponse
} from '../models/image-generation-request';

@Injectable({
  providedIn: 'root'
})
export class ImageGenerationService {
  private readonly apiUrl = `${environment.apiUrl}/ImageGeneration`;

  constructor(private http: HttpClient) { }

  generateImage(request: ImageGenerationRequest): Observable<ImageGenerationResponse> {
    return this.http.post<ImageGenerationResponse>(`${this.apiUrl}/generate`, request);
  }

  generateVariations(request: ImageVariationRequest): Observable<ImageVariationResponse> {
    return this.http.post<ImageVariationResponse>(`${this.apiUrl}/variations`, request);
  }

  getAvailableModels(): Observable<AvailableModelsResponse> {
    return this.http.get<AvailableModelsResponse>(`${this.apiUrl}/models`);
  }

  loadModel(modelName: string): Observable<boolean> {
    return this.http.post<boolean>(`${this.apiUrl}/models/${modelName}/load`, {});
  }

  isModelLoaded(modelName: string): Observable<boolean> {
    return this.http.get<boolean>(`${this.apiUrl}/models/${modelName}/status`);
  }

  getHealth(): Observable<string> {
    return this.http.get<string>(`${this.apiUrl}/health`);
  }
}
