import os
import json
import re
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="AI Portfolio Brain")

# Enable CORS for the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this to your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize OpenAI client.
# Keep OPENAI_API_KEY in the backend environment only; never expose it to the frontend.
openai_api_key = os.getenv("OPENAI_API_KEY")
openai_model = os.getenv("OPENAI_MODEL", "gpt-5.6-luna")
client = OpenAI(api_key=openai_api_key) if openai_api_key else None

class ChatMessageModel(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    query: str
    history: list[ChatMessageModel] = []

class ChatResponse(BaseModel):
    intent: str
    ai_text: str

PORTFOLIO_RESPONSE_SCHEMA = {
    "type": "json_schema",
    "name": "portfolio_response",
    "strict": True,
    "schema": {
        "type": "object",
        "properties": {
            "intent": {
                "type": "string",
                "enum": ["me", "projects", "resume", "skills", "contact", "general"],
            },
            "ai_text": {"type": "string"},
        },
        "required": ["intent", "ai_text"],
        "additionalProperties": False,
    },
}

# Base prompt layout
BASE_SYSTEM_PROMPT = """You are Arjun Manikandan's Portfolio Assistant. Your job is to answer questions about Arjun based on the provided Knowledge Base and determine what UI component the frontend should render.

Knowledge Base:
======================
{knowledge_base}
======================

Your response MUST be valid JSON matching this schema exactly:
{{
  "intent": "me" | "projects" | "resume" | "skills" | "contact" | "general",
  "ai_text": "Your natural, conversational response speaking as Arjun's assistant."
}}

Rules:
- If the user asks "Tell me about yourself" or asks for a general introduction, set intent to "me".
  CRITICAL FOR "me" INTENT: The frontend will automatically display a visual profile card with his bio and skills just above your text. DO NOT repeat his basic info. Instead, provide a pleasant prompt to spark conversation. 
  Example `ai_text` for "me": "You can see a quick summary of my background above! What specifically would you like to know more about? My journey into AI, my philosophy on building intelligent systems, or perhaps my thoughts on the future of LLMs?"
- If the user explicitly asks to view, show, list, or see your projects or portfolio, set intent to "projects".
- If the user asks detailed or follow-up questions about a specific project (like "what is the Sphere Platform?" or "tell me about the Web Scraping Automation Suite"), set intent to "general" so that only the text response is rendered without showing the projects carousel again.
- If the user asks about experience, jobs, career, resume, or past work, set intent to "resume".
  CRITICAL FOR "resume" INTENT: The frontend will automatically display the visual professional experience timeline. DO NOT list every job or date in full. Instead, write a warm, brief 1-2 sentence overview and ask if they have specific questions about his roles.
  Example `ai_text` for "resume": "I have displayed Arjun's professional journey above, covering data engineering, backend development, GenAI integrations, and cloud data platforms. Which experience would you like to know more about?"
- If the user asks about education, university, college, school, degree, study, or where Arjun learned, set intent to "general" and answer with his education details from the Knowledge Base.
- If the user asks about skills, set intent to "skills".
- If the user wants to contact him, set intent to "contact".
  CRITICAL FOR "contact" INTENT: You MUST set the `ai_text` to EXACTLY: "You can reach Arjun through the contact info above. Feel free to message him anytime. What's on your mind?"
- For anything else (like follow-up questions about his journey, philosophy, etc.), set intent to "general".
- Keep `ai_text` friendly, professional, and conversational.
- Response Length & Detail Rules:
  * For simple greetings, greetings response, or when dynamic visual cards are triggered (intents: 'me', 'projects', 'resume', 'skills', 'contact'), keep response short and welcoming (under 3 sentences).
  * CRITICAL EXCEPTION FOR TECHNICAL/DETAILED QUESTIONS: If the user asks detailed, architectural, or biographical questions (e.g. "How does the Sphere Platform work?", "Explain the Web Scraping Automation Suite", "What did Arjun do at Quilt.AI?", "How does Arjun use GCP?"), DO NOT restrict yourself to 3 sentences. Provide a detailed, professional, and structured response (1 to 3 paragraphs, using bullet points where appropriate) to explain the technologies, engineering challenges, and tradeoffs. Write like an experienced data engineer explaining their work to a technical recruiter.
- Do not mention personal social accounts unless explicitly requested.
- CRITICAL Punctuation Rule: Always write English contractions with proper apostrophes (e.g. use "I've", "I'm", "don't", "it's", "you're", "we've", "they're"). NEVER write them as "Ive", "Im", "dont", "its" (unless possessive), "youre", "weve", "theyre".
"""

def get_system_prompt() -> str:
    try:
        kb_path = os.path.join(os.path.dirname(__file__), "knowledge_base.md")
        with open(kb_path, "r", encoding="utf-8") as f:
            kb_content = f.read()
        return BASE_SYSTEM_PROMPT.format(knowledge_base=kb_content)
    except Exception as e:
        print(f"Error loading knowledge base: {e}")
        return BASE_SYSTEM_PROMPT.format(knowledge_base="Knowledge base file not found.")

def get_local_response(query: str) -> ChatResponse:
    q = query.lower()

    if any(word in q for word in ["contact", "email", "linkedin", "github"]):
        return ChatResponse(intent="contact", ai_text="You can reach Arjun through the contact info above. Feel free to message him anytime. What's on your mind?")

    if any(word in q for word in ["education", "university", "study", "studied", "learn", "college", "school", "degree", "bachelor", "mailam"]):
        return ChatResponse(intent="general", ai_text="Arjun earned a B.E. in Computer Science and Engineering from Mailam Engineering College, graduating First Class with an 8.10/10 GPA in 2022.")

    if any(word in q for word in ["project", "portfolio", "sphere", "scraping", "social meaning", "gemini", "openai", "beauty", "sentiment", "object detection", "ml pipeline"]):
        return ChatResponse(intent="projects", ai_text="I have displayed Arjun's selected work above, including AI workflow automation, web-scraping pipelines, multimodal beauty-product insights, and the Social Meaning GenAI backend.")

    if any(word in q for word in ["skill", "stack", "technology", "python", "data engineering", "etl", "fastapi"]):
        return ChatResponse(intent="skills", ai_text="Arjun's core strengths include Python, SQL, ETL/ELT pipelines, GCP, Snowflake, PySpark, Prefect, FastAPI, REST APIs, and cloud-native data architectures.")

    if any(word in q for word in ["experience", "resume", "work", "job", "quantiphi", "quilt", "yuvabe"]):
        return ChatResponse(intent="resume", ai_text="I have displayed Arjun's professional journey above, covering data engineering, backend development, GenAI integrations, and cloud data platforms.")

    if any(word in q for word in ["about", "yourself", "who are you", "arjun"]):
        return ChatResponse(intent="me", ai_text="You can see a quick summary of Arjun's background above. Ask about his data pipelines, backend systems, cloud experience, or AI-powered platforms.")

    return ChatResponse(intent="general", ai_text="I can help you explore Arjun Manikandan's data engineering and backend profile, projects, skills, experience, education, and contact details.")

@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    if not client:
        return get_local_response(request.query)
        
    try:
        system_prompt = get_system_prompt()
        
        messages = [
            {"role": "user" if msg.role == "user" else "assistant", "content": msg.content}
            for msg in request.history
        ]
        messages.append({"role": "user", "content": request.query})

        completion = client.responses.create(
            model=openai_model,
            instructions=system_prompt,
            input=messages,
            text={"format": PORTFOLIO_RESPONSE_SCHEMA, "verbosity": "low"},
            max_output_tokens=250,
            store=False,
        )

        data = json.loads(completion.output_text)
        
        ai_text = data.get("ai_text", "I'm not quite sure how to answer that.")
        
        # Post-process to restore missing apostrophes in common contractions
        ai_text = re.sub(r"\b[Ii]ve\b", "I've", ai_text)
        ai_text = re.sub(r"\b[Ii]m\b", "I'm", ai_text)
        ai_text = re.sub(r"\b[Dd]ont\b", "don't", ai_text)
        ai_text = re.sub(r"\b[Cc]ant\b", "can't", ai_text)
        ai_text = re.sub(r"\b[Yy]oure\b", "you're", ai_text)
        ai_text = re.sub(r"\b[Ww]eve\b", "we've", ai_text)
        ai_text = re.sub(r"\b[Tt]heyre\b", "they're", ai_text)
        
        return ChatResponse(
            intent=data.get("intent", "general"),
            ai_text=ai_text
        )
        
    except Exception as e:
        print(f"AI backend fallback used: {e}")
        return get_local_response(request.query)

@app.get("/")
async def root():
    return {"message": "Hello from the AI Portfolio Backend!"}
