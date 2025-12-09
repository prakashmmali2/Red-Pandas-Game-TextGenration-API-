"""
Fantasy Text Generator API
===========================
FastAPI-based API for generating fantasy game content using DistilGPT-2.
Includes web UI with gaming features like story building.
"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from typing import Optional, List
import uvicorn
import os
from TextGenration import GameTextGenerator

app = FastAPI(title="Fantasy Text Generator API", description="Generate fantasy game content with ML", version="1.0.0")

# Initialize generator
generator = GameTextGenerator()

# Pydantic models for request/response
class GenerationRequest(BaseModel):
    prompt: str = "A fantasy character name: "
    temperature: float = 0.7
    top_k: int = 50
    top_p: float = 0.95
    seed: Optional[int] = None
    max_length: int = 50

class GenerationResponse(BaseModel):
    generated_text: str
    parameters: dict

class StoryElement(BaseModel):
    type: str  # "name", "quest", "item", "lore"
    content: str
    parameters: dict

class StoryResponse(BaseModel):
    story_elements: List[StoryElement]
    full_story: str

# API Endpoints
@app.get("/test")
async def test_endpoint():
    """Simple test endpoint to verify routing."""
    return {"message": "API is working!", "status": "ok"}

@app.post("/generate", response_model=GenerationResponse)
async def generate_text(request: GenerationRequest):
    """Generate text using custom parameters."""
    try:
        text = generator.generate_text(
            prompt=request.prompt,
            temperature=request.temperature,
            top_k=request.top_k,
            top_p=request.top_p,
            seed=request.seed,
            max_length=request.max_length
        )

        return GenerationResponse(
            generated_text=text,
            parameters={
                "prompt": request.prompt,
                "temperature": request.temperature,
                "top_k": request.top_k,
                "top_p": request.top_p,
                "seed": request.seed,
                "max_length": request.max_length
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/generate/name")
async def generate_name(temperature: float = 0.7, seed: Optional[int] = None):
    """Generate a fantasy character name."""
    try:
        name = generator.generate_fantasy_name(temperature=temperature, seed=seed)
        return {"name": name, "parameters": {"temperature": temperature, "seed": seed}}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/generate/quest")
async def generate_quest(temperature: float = 0.7, seed: Optional[int] = None):
    """Generate a quest description."""
    try:
        quest = generator.generate_quest(temperature=temperature, seed=seed)
        return {"quest": quest, "parameters": {"temperature": temperature, "seed": seed}}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/generate/item")
async def generate_item(temperature: float = 0.7, seed: Optional[int] = None):
    """Generate a magical item description."""
    try:
        item = generator.generate_item_description(temperature=temperature, seed=seed)
        return {"item": item, "parameters": {"temperature": temperature, "seed": seed}}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/generate/lore")
async def generate_lore(temperature: float = 0.7, seed: Optional[int] = None):
    """Generate world lore text."""
    try:
        lore = generator.generate_lore_text(temperature=temperature, seed=seed)
        return {"lore": lore, "parameters": {"temperature": temperature, "seed": seed}}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/generate/story", response_model=StoryResponse)
async def generate_story(seed: Optional[int] = None):
    """Generate a complete fantasy story with multiple elements."""
    try:
        # Generate story elements with consistent seed for coherence
        base_seed = seed or 42

        name = generator.generate_fantasy_name(temperature=0.7, seed=base_seed)
        quest = generator.generate_quest(temperature=0.8, seed=base_seed + 1)
        item = generator.generate_item_description(temperature=0.7, seed=base_seed + 2)
        lore = generator.generate_lore_text(temperature=0.6, seed=base_seed + 3)

        story_elements = [
            StoryElement(type="name", content=name, parameters={"temperature": 0.7, "seed": base_seed}),
            StoryElement(type="quest", content=quest, parameters={"temperature": 0.8, "seed": base_seed + 1}),
            StoryElement(type="item", content=item, parameters={"temperature": 0.7, "seed": base_seed + 2}),
            StoryElement(type="lore", content=lore, parameters={"temperature": 0.6, "seed": base_seed + 3})
        ]

        # Create a cohesive story
        full_story = f"""In the ancient world of Eldoria, a legendary hero named {name} embarked on an epic quest.

{lore}

The hero's mission was clear: {quest}

Along the way, they discovered {item}

And so began an adventure that would be remembered for generations..."""

        return StoryResponse(story_elements=story_elements, full_story=full_story)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Web UI
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Serve the main web interface."""
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/story-builder", response_class=HTMLResponse)
async def story_builder(request: Request):
    """Serve the story builder game interface."""
    return templates.TemplateResponse("story_builder.html", {"request": request})

# Create templates directory and files
os.makedirs("templates", exist_ok=True)

# Create index.html
with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write("""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Fantasy Text Generator</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; }
        .container { background: rgba(255,255,255,0.1); padding: 20px; border-radius: 10px; margin: 20px 0; }
        .form-group { margin: 10px 0; }
        label { display: block; margin-bottom: 5px; }
        input, select { width: 100%; padding: 8px; border: none; border-radius: 5px; }
        button { background: #4CAF50; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; margin: 5px; }
        button:hover { background: #45a049; }
        .result { background: rgba(255,255,255,0.2); padding: 15px; border-radius: 5px; margin: 10px 0; white-space: pre-wrap; }
        .game-section { text-align: center; margin: 20px 0; }
    </style>
</head>
<body>
    <h1>🎮 Fantasy Text Generator</h1>
    <p>Generate fantasy game content using AI! No GPU required.</p>

    <div class="game-section">
        <a href="/story-builder"><button style="background: #FF6B6B;">🎲 Play Story Builder Game</button></a>
    </div>

    <div class="container">
        <h2>Custom Generation</h2>
        <form id="generateForm">
            <div class="form-group">
                <label for="prompt">Prompt:</label>
                <input type="text" id="prompt" value="A fantasy character name: " required>
            </div>
            <div class="form-group">
                <label for="temperature">Temperature (0.1-2.0):</label>
                <input type="number" id="temperature" value="0.7" min="0.1" max="2.0" step="0.1">
            </div>
            <div class="form-group">
                <label for="top_k">Top-K (1-100):</label>
                <input type="number" id="top_k" value="50" min="1" max="100">
            </div>
            <div class="form-group">
                <label for="top_p">Top-P (0.1-1.0):</label>
                <input type="number" id="top_p" value="0.95" min="0.1" max="1.0" step="0.05">
            </div>
            <div class="form-group">
                <label for="seed">Seed (optional):</label>
                <input type="number" id="seed" placeholder="Random if empty">
            </div>
            <div class="form-group">
                <label for="max_length">Max Length:</label>
                <input type="number" id="max_length" value="50" min="10" max="200">
            </div>
            <button type="submit">Generate Text</button>
        </form>
        <div id="result" class="result" style="display: none;"></div>
    </div>

    <div class="container">
        <h2>Quick Generators</h2>
        <button onclick="generateQuick('name')">Generate Name</button>
        <button onclick="generateQuick('quest')">Generate Quest</button>
        <button onclick="generateQuick('item')">Generate Item</button>
        <button onclick="generateQuick('lore')">Generate Lore</button>
        <div id="quickResult" class="result" style="display: none;"></div>
    </div>

    <script>
        document.getElementById('generateForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            const resultDiv = document.getElementById('result');
            resultDiv.style.display = 'block';
            resultDiv.textContent = 'Generating...';

            const data = {
                prompt: document.getElementById('prompt').value,
                temperature: parseFloat(document.getElementById('temperature').value),
                top_k: parseInt(document.getElementById('top_k').value),
                top_p: parseFloat(document.getElementById('top_p').value),
                seed: document.getElementById('seed').value ? parseInt(document.getElementById('seed').value) : null,
                max_length: parseInt(document.getElementById('max_length').value)
            };

            try {
                const response = await fetch('/generate', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(data)
                });
                const result = await response.json();
                resultDiv.textContent = `Generated: ${result.generated_text}\\n\\nParameters: ${JSON.stringify(result.parameters, null, 2)}`;
            } catch (error) {
                resultDiv.textContent = 'Error: ' + error.message;
            }
        });

        async function generateQuick(type) {
            const resultDiv = document.getElementById('quickResult');
            resultDiv.style.display = 'block';
            resultDiv.textContent = 'Generating...';

            try {
                const response = await fetch(`/generate/${type}`);
                const result = await response.json();
                resultDiv.textContent = `${type.toUpperCase()}: ${result[type] || result.name || result.quest || result.item || result.lore}`;
            } catch (error) {
                resultDiv.textContent = 'Error: ' + error.message;
            }
        }
    </script>
</body>
</html>""")

# Create story_builder.html
with open("templates/story_builder.html", "w", encoding="utf-8") as f:
    f.write("""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Story Builder Game</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 900px; margin: 0 auto; padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; }
        .container { background: rgba(255,255,255,0.1); padding: 20px; border-radius: 10px; margin: 20px 0; }
        .story-section { background: rgba(255,255,255,0.2); padding: 15px; border-radius: 5px; margin: 10px 0; min-height: 100px; }
        .element { background: rgba(255,255,255,0.3); padding: 10px; margin: 5px; border-radius: 5px; display: inline-block; }
        button { background: #4CAF50; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; margin: 5px; }
        button:hover { background: #45a049; }
        .score { font-size: 1.2em; font-weight: bold; color: #FFD700; }
        .game-controls { text-align: center; }
    </style>
</head>
<body>
    <h1>🎲 Fantasy Story Builder Game</h1>
    <p>Build your epic fantasy story by generating elements! Each generation costs creativity points.</p>

    <div class="container">
        <div class="score">Creativity Points: <span id="score">100</span></div>
        <div class="game-controls">
            <button onclick="generateElement('name')">Generate Hero Name (10 pts)</button>
            <button onclick="generateElement('quest')">Generate Quest (15 pts)</button>
            <button onclick="generateElement('item')">Generate Magic Item (12 pts)</button>
            <button onclick="generateElement('lore')">Generate Lore (20 pts)</button>
            <button onclick="generateFullStory()">Build Complete Story (50 pts)</button>
            <button onclick="resetGame()">Reset Game</button>
        </div>
    </div>

    <div class="container">
        <h2>Your Story Elements</h2>
        <div id="storyElements" class="story-section">
            <p>Generate elements to build your story!</p>
        </div>
    </div>

    <div class="container">
        <h2>Complete Story</h2>
        <div id="fullStory" class="story-section" style="display: none;">
            <p>Your epic tale will appear here...</p>
        </div>
    </div>

    <script>
        let score = 100;
        let storyElements = { name: null, quest: null, item: null, lore: null };

        function updateScore() {
            document.getElementById('score').textContent = score;
        }

        function updateStoryDisplay() {
            const container = document.getElementById('storyElements');
            container.innerHTML = '';

            for (const [type, content] of Object.entries(storyElements)) {
                if (content) {
                    container.innerHTML += `<div class="element"><strong>${type.toUpperCase()}:</strong> ${content}</div>`;
                }
            }

            if (!container.innerHTML) {
                container.innerHTML = '<p>Generate elements to build your story!</p>';
            }
        }

        async function generateElement(type) {
            const costs = { name: 10, quest: 15, item: 12, lore: 20 };
            const cost = costs[type];

            if (score < cost) {
                alert('Not enough creativity points!');
                return;
            }

            try {
                const response = await fetch(`/generate/${type}`);
                const result = await response.json();
                storyElements[type] = result[type] || result.name || result.quest || result.item || result.lore;
                score -= cost;
                updateScore();
                updateStoryDisplay();
            } catch (error) {
                alert('Error generating content: ' + error.message);
            }
        }

        async function generateFullStory() {
            if (score < 50) {
                alert('Not enough creativity points! Need 50 for a complete story.');
                return;
            }

            try {
                const response = await fetch('/generate/story');
                const result = await response.json();

                // Update elements
                result.story_elements.forEach(element => {
                    storyElements[element.type] = element.content;
                });

                // Show full story
                document.getElementById('fullStory').style.display = 'block';
                document.getElementById('fullStory').innerHTML = `<pre>${result.full_story}</pre>`;

                score -= 50;
                updateScore();
                updateStoryDisplay();
            } catch (error) {
                alert('Error generating story: ' + error.message);
            }
        }

        function resetGame() {
            score = 100;
            storyElements = { name: null, quest: null, item: null, lore: null };
            document.getElementById('fullStory').style.display = 'none';
            updateScore();
            updateStoryDisplay();
        }

        updateScore();
        updateStoryDisplay();
    </script>
</body>
</html>""")

if __name__ == "__main__":
    print("🚀 Starting Fantasy Text Generator API...")
    print("📱 Web UI available at: http://localhost:8000")
    print("📚 API docs at: http://localhost:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)
