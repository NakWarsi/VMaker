import { Component, OnInit, ChangeDetectorRef, NgZone, ApplicationRef, ChangeDetectionStrategy } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule, ReactiveFormsModule, FormBuilder, FormGroup, FormControl, Validators } from '@angular/forms';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { MatButtonModule } from '@angular/material/button';
import { MatSelectModule } from '@angular/material/select';
import { MatCardModule } from '@angular/material/card';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';
import { MatSnackBar, MatSnackBarModule } from '@angular/material/snack-bar';
import { MatIconModule } from '@angular/material/icon';
import { MatChipsModule } from '@angular/material/chips';

import { ImageGenerationService } from '../../Services/image-generation.service';
import { ImageGenerationRequest, ImageGenerationResponse, ModelInfo } from '../../models/image-generation-request';

@Component({
  selector: 'app-image-generator',
  standalone: true,
  imports: [
    CommonModule,
    FormsModule,
    ReactiveFormsModule,
    MatFormFieldModule,
    MatInputModule,
    MatButtonModule,
    MatSelectModule,
    MatCardModule,
    MatProgressSpinnerModule,
    MatSnackBarModule,
    MatIconModule,
    MatChipsModule
  ],
  templateUrl: './image-generator.component.html',
  styleUrls: ['./image-generator.component.scss'],
  changeDetection: ChangeDetectionStrategy.OnPush
})
export class ImageGeneratorComponent implements OnInit {
  generationForm: FormGroup;
  isGenerating = false;
  generatedImage?: string;
  availableModels: ModelInfo[] = [];
  selectedModel = 'runwayml/stable-diffusion-v1-5';

  styles = [
    { value: 'realistic', label: 'Realistic' },
    { value: 'artistic', label: 'Artistic' },
    { value: 'cartoon', label: 'Cartoon' },
    { value: 'anime', label: 'Anime' },
    { value: 'photographic', label: 'Photographic' }
  ];

  quickPrompts = [
    'A majestic lion in the African savanna at golden hour',
    'A dreamy forest with floating lanterns and magical creatures',
    'A cute robot playing with a cat in a colorful garden',
    'A young warrior with flowing hair standing on a mountain peak',
    'A professional portrait of a chef in a modern kitchen',
    'A cyberpunk cityscape at night with neon lights and flying cars',
    'A serene lake surrounded by autumn trees, oil painting style',
    'A futuristic spaceship interior with holographic displays'
  ];

  constructor(
    private fb: FormBuilder,
    private imageService: ImageGenerationService,
    private snackBar: MatSnackBar,
    private cdr: ChangeDetectorRef,
    private ngZone: NgZone,
    private appRef: ApplicationRef
  ) {
    this.generationForm = this.fb.group({
      prompt: ['', [Validators.required, Validators.minLength(1), Validators.maxLength(1000)]],
      width: [512, [Validators.required, Validators.min(256), Validators.max(1024)]],
      height: [512, [Validators.required, Validators.min(256), Validators.max(1024)]],
      steps: [50, [Validators.required, Validators.min(10), Validators.max(100)]],
      guidanceScale: [7.5, [Validators.required, Validators.min(1), Validators.max(20)]],
      seed: [null],
      style: ['realistic', Validators.required]
    });
  }

  ngOnInit(): void {
    this.loadAvailableModels();
  }

  loadAvailableModels(): void {
    this.imageService.getAvailableModels().subscribe({
      next: (response) => {
        this.availableModels = response.models;
        this.selectedModel = response.currentModel || 'runwayml/stable-diffusion-v1-5';
      },
      error: (error) => {
        console.error('Error loading models:', error);
        // Provide fallback models when backend is not available
        this.availableModels = [
          {
            name: 'runwayml/stable-diffusion-v1-5',
            displayName: 'Stable Diffusion v1.5',
            description: 'High-quality image generation model',
            isAvailable: true
          },
          {
            name: 'stabilityai/stable-diffusion-2-1',
            displayName: 'Stable Diffusion v2.1',
            description: 'Improved version with better quality',
            isAvailable: true
          }
        ];
        this.selectedModel = 'runwayml/stable-diffusion-v1-5';
        this.showMessage('Backend not available - using demo mode', 'error');
      }
    });
  }

  generateImage(): void {
    if (this.generationForm.valid && !this.isGenerating) {
      this.ngZone.run(() => {
        this.isGenerating = true;
        this.generatedImage = undefined;
        this.cdr.detectChanges();
      });

      const request: ImageGenerationRequest = {
        ...this.generationForm.value,
        modelName: this.selectedModel
      };

      this.imageService.generateImage(request).subscribe({
        next: (response: ImageGenerationResponse) => {
          this.ngZone.run(() => {
            this.isGenerating = false;
            if (response.success && response.imageBase64) {
              this.generatedImage = `data:image/png;base64,${response.imageBase64}`;
              this.showMessage('Image generated successfully!', 'success');
            } else {
              this.showMessage(response.errorMessage || 'Failed to generate image', 'error');
            }
            this.cdr.detectChanges();
          });
        },
        error: (error) => {
          this.isGenerating = false;
          console.error('Error generating image:', error);
          
          // Demo mode: Show a placeholder image when backend is not available
          if (error.status === 0 || error.status === 404) {
            this.generatedImage = 'data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iNTEyIiBoZWlnaHQ9IjUxMiIgdmlld0JveD0iMCAwIDUxMiA1MTIiIGZpbGw9Im5vbmUiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI+CjxyZWN0IHdpZHRoPSI1MTIiIGhlaWdodD0iNTEyIiBmaWxsPSIjRjVGNUY1Ii8+Cjx0ZXh0IHg9IjI1NiIgeT0iMjU2IiBmb250LWZhbWlseT0iQXJpYWwiIGZvbnQtc2l6ZT0iMjQiIGZpbGw9IiM5OTk5OTkiIHRleHQtYW5jaG9yPSJtaWRkbGUiIGR5PSIuM2VtIj5EZW1vIE1vZGU8L3RleHQ+Cjx0ZXh0IHg9IjI1NiIgeT0iMjg2IiBmb250LWZhbWlseT0iQXJpYWwiIGZvbnQtc2l6ZT0iMTYiIGZpbGw9IiM5OTk5OTkiIHRleHQtYW5jaG9yPSJtaWRkbGUiIGR5PSIuM2VtIj5CYWNrZW5kIG5vdCBhdmFpbGFibGU8L3RleHQ+Cjwvc3ZnPgo=';
            this.showMessage('Demo mode: Backend not available. This is a placeholder image.', 'error');
          } else {
            this.showMessage('Error generating image. Please try again.', 'error');
          }
        }
      });
    }
  }

  onModelChange(modelName: string): void {
    this.selectedModel = modelName;
  }

  setPrompt(prompt: string): void {
    this.generationForm.patchValue({ prompt });
  }

  downloadImage(): void {
    if (this.generatedImage) {
      const link = document.createElement('a');
      link.download = `generated-image-${Date.now()}.png`;
      link.href = this.generatedImage;
      link.click();
    }
  }

  private showMessage(message: string, type: 'success' | 'error'): void {
    this.snackBar.open(message, 'Close', {
      duration: 5000,
      panelClass: type === 'success' ? ['success-snackbar'] : ['error-snackbar']
    });
  }

  get promptControl() {
    return this.generationForm.get('prompt');
  }

  get widthControl() {
    return this.generationForm.get('width');
  }

  get heightControl() {
    return this.generationForm.get('height');
  }

  get stepsControl() {
    return this.generationForm.get('steps') as FormControl<number>;
  }

  get guidanceScaleControl() {
    return this.generationForm.get('guidanceScale') as FormControl<number>;
  }
}
