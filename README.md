# BlindAssist - Mobile Application for Visually Impaired Users

A full-stack mobile application designed to assist blind and visually impaired users with daily life challenges using AI-powered features.

## Features

- **Scene Description**: Camera-based AI description of surroundings
- **Text Reading (OCR)**: Scan and read printed text aloud
- **Navigation Assistance**: Turn-by-turn voice navigation
- **Emergency Help**: Quick access to emergency services and contacts

## Project Structure

```
blind-people-app/
├── frontend/                 # React Native (Expo) mobile app
│   ├── App.js               # App entry point
│   ├── src/
│   │   ├── screens/         # App screens
│   │   ├── components/      # Reusable UI components
│   │   ├── services/        # API and utility services
│   │   ├── hooks/           # Custom React hooks
│   │   ├── constants/       # Configuration constants
│   │   └── navigation/      # Navigation setup
│   └── package.json
│
└── backend/                  # Node.js + Express API server
    ├── server.js            # Server entry point
    ├── src/
    │   ├── routes/          # API route definitions
    │   ├── controllers/     # Request handlers
    │   ├── services/        # Business logic & AI integration
    │   └── middleware/      # Express middleware
    ├── config/              # Configuration
    └── package.json
```

## Getting Started

### Prerequisites

- Node.js 18+
- npm or yarn
- Expo CLI (`npm install -g expo-cli`)
- iOS Simulator (Mac) or Android Emulator, or physical device

### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Install dependencies
npm install

# Copy environment file
cp .env.example .env

# Start development server
npm run dev
```

The API will be available at `http://localhost:3000`

### Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start Expo development server
npx expo start
```

Scan the QR code with Expo Go app or run on simulator/emulator.

### Connecting Frontend to Backend

1. Find your machine's local IP address
2. Update `API_BASE_URL` in `frontend/src/constants/config.js`:
   ```javascript
   export const API_BASE_URL = 'http://YOUR_LOCAL_IP:3000/api';
   ```

## API Endpoints

### POST /api/describe
Analyze image and describe the scene.

**Request:**
```json
{
  "image": "base64_encoded_image",
  "options": {
    "detailLevel": "standard"
  }
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "description": "Scene description text",
    "objects": [{ "name": "table", "position": "center", "confidence": 0.95 }],
    "colors": ["brown", "white"]
  }
}
```

### POST /api/read-text
Extract text from image using OCR.

**Request:**
```json
{
  "image": "base64_encoded_image"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "text": "Extracted text content",
    "confidence": 0.94,
    "language": "en"
  }
}
```

### POST /api/navigate
Get navigation instructions.

**Request:**
```json
{
  "destination": "Coffee Shop",
  "action": "start"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "instruction": "Head straight for 30 meters",
    "distance": 30,
    "unit": "meters",
    "direction": "straight",
    "estimatedTime": "5 minutes"
  }
}
```

### POST /api/emergency
Handle emergency requests.

**Request:**
```json
{
  "type": "share_location",
  "contacts": [{ "name": "John", "phone": "+1234567890" }]
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "message": "Location shared with emergency contacts",
    "contactsNotified": ["John"]
  }
}
```

## Accessibility Features

### Voice-First Design
- All interactions can be performed via voice commands
- Screen reader compatible (TalkBack/VoiceOver)
- Text-to-speech feedback for all actions

### Touch Accessibility
- Large touch targets (minimum 48x48dp)
- Simple gesture patterns
- Haptic feedback for confirmations

### Screen Reader Support
- Proper accessibility labels on all elements
- Logical focus order
- Live region announcements

## Future AI Integration

The backend is designed for easy integration with AI services:

1. **Vision API**: Replace mock in `visionService.js`
   - Google Cloud Vision
   - Azure Computer Vision
   - OpenAI Vision

2. **OCR API**: Replace mock in `ocrService.js`
   - Google Cloud Vision OCR
   - Azure Read API
   - Tesseract

3. **Navigation API**: Replace mock in `navigationService.js`
   - Google Maps Platform
   - Mapbox
   - HERE Technologies

## Tech Stack

### Frontend
- React Native with Expo
- React Navigation
- Expo Camera, Speech, Haptics
- Custom accessibility components

### Backend
- Node.js + Express
- RESTful API design
- Modular service architecture
- Rate limiting and security middleware

## License

MIT License
