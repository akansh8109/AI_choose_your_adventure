# AI Choose Your Adventure Story Generator

An interactive web application that creates AI-powered "Choose Your Adventure" stories with branching narratives. This application provides a beautiful, responsive interface for creating immersive storytelling experiences.

## Features

- 🎨 **Modern UI/UX**: Beautiful, responsive design with smooth animations
- 🤖 **AI-Powered Storytelling**: Uses Google's Gemini AI to generate dynamic story segments
- 📚 **Interactive Choices**: Multiple story paths with meaningful consequences
- 📱 **Mobile-Friendly**: Works perfectly on all devices
- 📋 **Story History**: Complete story journey with all your choices
- ⚡ **Real-time Feedback**: Instant story generation and user feedback
- 🎯 **Multiple Genres**: Fantasy, Sci-Fi, Mystery, Horror, Adventure, and more

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd election-manifesto-generator
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Run the application**
   ```bash
   python app.py
   ```

2. **Open your browser**
   Navigate to `http://localhost:5001`

3. **Create your adventure**
   - Choose a story genre (Fantasy, Sci-Fi, Mystery, etc.)
   - Describe your main character
   - Set the story's location/world
   - Define the main theme
   - Click "Begin Your Adventure"

4. **Make choices**
   - Read each story segment
   - Choose from 3 different options
   - Watch your story unfold based on your decisions
   - Continue until you're ready to end

5. **Complete your story**
   - Click "End Story" to get a conclusion
   - View your complete story journey
   - Copy or download your adventure

## Project Structure

```
election-manifesto-generator/
├── app.py                 # Flask application
├── utils.py              # AI story generation logic
├── templates/
│   └── index.html       # Main HTML template
├── static/
│   ├── css/
│   │   └── style.css    # Modern CSS styles
│   └── js/
│       └── script.js    # Frontend JavaScript
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## API Endpoints

- `GET /` - Main application page
- `POST /start_story` - Begin a new adventure
- `POST /continue_story` - Continue story based on choice
- `POST /end_story` - Generate story conclusion

### Start Story API

**Request:**
```json
{
    "genre": "Fantasy",
    "protagonist": "A brave knight",
    "setting": "A medieval castle",
    "theme": "Redemption"
}
```

**Response:**
```json
{
    "success": true,
    "story_segment": "Generated story opening...",
    "choices": ["Choice 1", "Choice 2", "Choice 3"],
    "story_id": "story_Fantasy_A_brave_knight"
}
```

### Continue Story API

**Request:**
```json
{
    "current_story": "Previous story segment...",
    "selected_choice": "Choice 1",
    "genre": "Fantasy",
    "protagonist": "A brave knight"
}
```

**Response:**
```json
{
    "success": true,
    "story_segment": "Next story segment...",
    "choices": ["New Choice 1", "New Choice 2", "New Choice 3"]
}
```

## Technologies Used

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **AI**: Google Gemini API
- **Styling**: Custom CSS with modern design patterns
- **Icons**: Font Awesome
- **Fonts**: Inter (Google Fonts)

## Features in Detail

### Story Generation
- **Dynamic Narratives**: AI generates unique story segments based on your choices
- **Genre-Specific**: Different writing styles and themes for each genre
- **Character Development**: Protagonist evolves throughout the story
- **Meaningful Choices**: Each decision affects the story's direction

### Interactive Experience
- **Real-time Generation**: Instant story creation as you make choices
- **Choice Buttons**: Beautiful, animated choice selection interface
- **Story Progression**: Seamless flow between story segments
- **Keyboard Shortcuts**: Use number keys (1-3) for quick choice selection

### Story Management
- **Story History**: Complete record of your adventure journey
- **Copy & Download**: Easy sharing and saving of your stories
- **Restart Functionality**: Start new adventures anytime
- **Story Conclusion**: AI-generated endings based on your path

## Available Genres

- **Fantasy**: Magic, dragons, and epic quests
- **Science Fiction**: Space exploration and futuristic technology
- **Mystery**: Detective stories and puzzling scenarios
- **Horror**: Spooky and suspenseful tales
- **Adventure**: Action-packed exploration stories
- **Romance**: Love stories and relationship dramas
- **Historical**: Period pieces and historical fiction
- **Western**: Cowboy adventures and frontier tales
- **Cyberpunk**: High-tech, low-life dystopian stories
- **Steampunk**: Victorian-era science fiction

## Customization

### Story Elements
The AI generation logic is in `utils.py`. You can modify the prompts or add new genres by updating this file.

### Styling
The application uses modern CSS with glassmorphism effects. You can easily customize colors, fonts, and other visual elements by modifying `static/css/style.css`.

## Keyboard Shortcuts

- **1, 2, 3**: Quick choice selection
- **Ctrl/Cmd + Enter**: Submit story setup form
- **Escape**: Restart story (when in story mode)

## Browser Support

- Chrome (recommended)
- Firefox
- Safari
- Edge

## License

This project is open source and available under the MIT License.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Support

If you encounter any issues or have questions, please open an issue on the repository.

## Example Story Flow

1. **Setup**: Choose Fantasy genre, protagonist "A young wizard", setting "Ancient magical academy", theme "Discovery"
2. **Opening**: AI generates an engaging introduction to your wizard at the academy
3. **Choice 1**: Choose from options like "Explore the forbidden library", "Join a study group", or "Practice magic alone"
4. **Story Continues**: AI generates the next segment based on your choice
5. **More Choices**: Continue making decisions that shape your story
6. **Conclusion**: AI provides a satisfying ending based on your journey
7. **Save**: Copy or download your complete adventure story
