# 🎨 TTADog - TextToImageDog Application

A modern web application for AI-powered text-to-image generation using .NET 8 backend and Angular frontend, integrated with the original Python Stable Diffusion implementation.

## ✨ Features

- **Text-to-Image Generation**: Convert text prompts into high-quality images using Stable Diffusion
- **Multiple AI Models**: Support for various Stable Diffusion models (v1.5, v2.1, v1.4)
- **Artistic Styles**: Realistic, artistic, cartoon, anime, and photographic styles
- **Advanced Parameters**: Control steps, guidance scale, seed, and image dimensions
- **Modern UI**: Beautiful Angular Material Design interface
- **RESTful API**: Clean .NET 8 Web API with proper error handling
- **Real-time Generation**: Live image generation with progress indicators
- **Image Download**: Download generated images directly from the browser
- **Quick Prompts**: Pre-built example prompts for easy testing
- **Responsive Design**: Works perfectly on desktop and mobile devices

## 🏗️ Architecture

```
TTADog/
├── TTADog.API/              # .NET 8 Web API Backend
│   ├── Controllers/         # API endpoints
│   ├── Program.cs          # Application configuration
│   └── appsettings.json    # Configuration settings
├── TtaDod.Core/            # Core business logic
│   ├── Models/             # Data models
│   ├── Interfaces/         # Service contracts
├── TtaDog.Service/         # Service layer
│   └── Services/           # Business services
├── TtaDog.Infra/           # Infrastructure layer
└── TtaDog.UI/              # Angular Frontend
    └── TtaDog.UI/
        ├── src/app/
        │   ├── components/ # Angular components
        │   ├── services/   # API communication
        │   └── models/     # TypeScript interfaces
        └── package.json   # Angular dependencies
```

## 🚀 Quick Start

### Prerequisites

- .NET 8 SDK
- Node.js 18+ and npm
- Python 3.8+ with the original TextToImageDog dependencies
- Git

### Backend Setup (.NET 8)

1. **Navigate to the backend directory**:
   ```bash
   cd TTADog/TTADog.API
   ```

2. **Restore dependencies**:
   ```bash
   dotnet restore
   ```

3. **Update configuration** (optional):
   Edit `appsettings.json` to configure:
   - Python script path
   - Image output directory

4. **Run the API**:
   ```bash
   dotnet run
   ```

   The API will be available at `https://localhost:7001`

### Frontend Setup (Angular)

1. **Navigate to the frontend directory**:
   ```bash
   cd TTADog/TtaDog.UI/TtaDog.UI
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Run the development server**:
   ```bash
   ng serve
   ```

   The application will be available at `http://localhost:4200`

### Quick Start Script

Use the provided batch script to start both applications:

```bash
# Windows
start.bat
```

## 📋 API Endpoints

### Image Generation
- `POST /api/ImageGeneration/generate` - Generate image from text prompt
- `POST /api/ImageGeneration/variations` - Generate image variations
- `GET /api/ImageGeneration/models` - Get available AI models
- `POST /api/ImageGeneration/models/{modelName}/load` - Load specific model
- `GET /api/ImageGeneration/models/{modelName}/status` - Check model status
- `GET /api/ImageGeneration/health` - Health check

### Request/Response Models

#### Image Generation Request
```json
{
  "prompt": "A majestic lion in the African savanna",
  "width": 512,
  "height": 512,
  "steps": 50,
  "guidanceScale": 7.5,
  "seed": 42,
  "style": "realistic",
  "modelName": "runwayml/stable-diffusion-v1-5"
}
```

#### Image Generation Response
```json
{
  "success": true,
  "imageBase64": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAA...",
  "imageUrl": "/generated-images/image_20231201_120000_abc123.png",
  "prompt": "A majestic lion in the African savanna",
  "width": 512,
  "height": 512,
  "steps": 50,
  "guidanceScale": 7.5,
  "seed": 42,
  "style": "realistic",
  "modelName": "runwayml/stable-diffusion-v1-5",
  "generatedAt": "2023-12-01T12:00:00Z"
}
```

## 🎨 Available Styles

- **Realistic**: High-quality, photorealistic images
- **Artistic**: Oil painting, masterpiece style
- **Cartoon**: Animated, colorful cartoon style
- **Anime**: Japanese manga/anime style
- **Photographic**: Professional photography style

## 🔧 Configuration

### Backend Configuration (`appsettings.json`)

```json
{
  "PythonScriptPath": "../TextToImageDog/text_to_image.py",
  "ImageOutputDirectory": "wwwroot/generated-images",
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.AspNetCore": "Warning"
    }
  }
}
```

### Frontend Configuration

Update the API URL in `src/app/services/image-generation.service.ts` if needed:

```typescript
private readonly apiUrl = 'https://localhost:7001/api/ImageGeneration';
```

## 🧪 Testing

### Backend Testing

```bash
cd TTADog.API
dotnet test
```

### Frontend Testing

```bash
cd TtaDog.UI/TtaDog.UI
ng test
```

### Manual Testing

1. Start both backend and frontend
2. Open `http://localhost:4200`
3. Enter a prompt like "A beautiful sunset over mountains"
4. Adjust parameters as desired
5. Click "Generate Image"
6. Wait for the image to be generated
7. Download the image if satisfied

## 🚀 Deployment

### Backend Deployment

1. **Build the application**:
   ```bash
   dotnet publish -c Release -o ./publish
   ```

2. **Deploy to your preferred platform** (Azure, AWS, etc.)

### Frontend Deployment

1. **Build for production**:
   ```bash
   ng build --configuration production
   ```

2. **Deploy the `dist` folder** to your web server

## 🔒 Security Considerations

- The application uses CORS to allow communication between frontend and backend
- Input validation is implemented on both client and server side
- File uploads are validated and sanitized
- API endpoints are protected with proper error handling

## 🐛 Troubleshooting

### Common Issues

1. **Python script not found**:
   - Ensure the Python script path in `appsettings.json` is correct
   - Verify the original TextToImageDog project is accessible

2. **CORS errors**:
   - Check that the frontend URL is included in the CORS policy
   - Verify the backend is running on the correct port

3. **Image generation fails**:
   - Check Python dependencies are installed
   - Verify GPU/CPU resources are available
   - Check the application logs for detailed error messages

4. **Frontend not loading**:
   - Ensure all npm dependencies are installed
   - Check for TypeScript compilation errors
   - Verify the Angular development server is running

### Getting Help

1. Check the application logs for detailed error messages
2. Verify all prerequisites are installed and configured
3. Test the Python script independently
4. Check network connectivity between frontend and backend

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [Stable Diffusion](https://github.com/CompVis/stable-diffusion) by CompVis
- [Angular](https://angular.io/) by Google
- [.NET](https://dotnet.microsoft.com/) by Microsoft
- [Angular Material](https://material.angular.io/) for the UI components

## 📞 Support

For support and questions:
- Create an issue on GitHub
- Check the documentation
- Review the troubleshooting section

---

**Happy Image Generation! 🎨✨**
