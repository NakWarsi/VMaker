import { Component, signal } from '@angular/core';
import { ImageGeneratorComponent } from './components/image-generator/image-generator.component';

@Component({
  selector: 'app-root',
  imports: [ImageGeneratorComponent],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App {
  protected readonly title = signal('TtaDog.UI');
}
