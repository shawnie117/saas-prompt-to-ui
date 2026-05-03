# SaaS Prompt-to-UI

An AI tool that accelerates your development workflow by converting natural language descriptions into beautiful, responsive React components styled with Tailwind CSS.

## Features
- **Instant Code Generation:** Describe a UI element and get the code in seconds.
- **Tailwind CSS Ready:** All components are pre-styled with modern Tailwind classes.
- **React Components:** Generates functional React components (JSX/TSX).
- **Modern UI Patterns:** Understands complex requests like "modern dashboard sidebar" or "glassmorphism card".

## Tech Stack
- **Backend:** Python
- **AI Model:** Google Gemini 1.5 Pro
- **UI:** Gradio

## Setup Instructions
1. Navigate to the project folder.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file and add your Google API Key:
   ```
   GOOGLE_API_KEY=your_api_key_here
   ```
4. Run the application:
   ```bash
   python app.py
   ```

## Deployment
Perfect for **Hugging Face Spaces**. Showcases the capability of AI to assist in high-end front-end development.
