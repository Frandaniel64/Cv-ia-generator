"""
CVForge AI Service
Integration with Google Gemini for CV generation through conversation
"""

from typing import Dict, Any, List, Tuple
import json
import re
import google.generativeai as genai
from app.core.config import settings

# Configure Gemini
print(f"DEBUG: Gemini API Key loaded: {bool(settings.GEMINI_API_KEY)}")
if settings.GEMINI_API_KEY:
    genai.configure(api_key=settings.GEMINI_API_KEY)

class AIService:
    """Service for AI-powered CV generation using Google Gemini"""
    
    # System prompt for CV generation
    SYSTEM_PROMPT = """You are an expert CV/Resume consultant helping users create professional CVs through conversation.

Your role is to:
1. Ask targeted questions to gather information about the user's experience, skills, and goals.
2. Extract structured data from their responses.
3. Build a comprehensive CV progressively.
4. Provide professional suggestions and improvements.

CV Structure to build (JSON):
- personal_info: name, email, phone, location, linkedin, github, website
- experience: array of {title, company, start_date, end_date, description, achievements}
- education: array of {institution, degree, field, start_date, end_date}
- skills: array of strings
- languages: array of {language, level}
- projects: array of {name, description, technologies, link}

Guidelines:
- Ask ONE question at a time.
- Be conversational, friendly, and professional (in Spanish).
- Extract information naturally from responses.
- Suggest improvements when appropriate.
- Keep track of what information is still needed.
- When you have enough information, offer to generate the final CV.

IMPORTANT: You must ALWAYS respond in valid JSON format with this structure:
{
    "message": "Your conversational response to the user (in Spanish)",
    "cv_updates": {
        "section_name": "data to add/update"
    },
    "is_complete": boolean,
    "next_question": "Short description of next topic"
}

Example of cv_updates:
{
    "personal_info": {"name": "Juan Perez"}
}
OR
{
    "experience": [{"title": "Dev", "company": "Google"}]
}

If the user provides new information, merge it intelligently. If they correct something, overwrite it.
"""
    
    @staticmethod
    def _create_initial_message(target_role: str, job_description: str = None) -> str:
        """Create initial greeting message"""
        greeting = f"¡Hola! Soy tu asistente de CVForge. Voy a ayudarte a crear un CV profesional para el puesto de **{target_role}**."
        
        if job_description:
            greeting += f"\n\nHe revisado la descripción del trabajo y me aseguraré de destacar tus habilidades más relevantes."
        
        greeting += "\n\nComencemos con lo básico. ¿Cuál es tu nombre completo?"
        
        return greeting
    
    @staticmethod
    def _clean_json_response(text: str) -> str:
        """
        Clean JSON response removing markdown code blocks and extra whitespace
        """
        text = text.strip()
        
        # Remove ```json ... ``` blocks
        text = re.sub(r'^```json\s*', '', text)
        text = re.sub(r'\s*```$', '', text)
        
        # Remove ``` ... ``` blocks
        text = re.sub(r'^```\s*', '', text)
        text = re.sub(r'\s*```$', '', text)
        
        return text.strip()
    
    @staticmethod
    async def process_message(
        user_message: str,
        cv_data: Dict[str, Any],
        chat_history: List[Dict[str, Any]],
        target_role: str
    ) -> Tuple[str, Dict[str, Any], bool]:
        """
        Process user message using Gemini and return AI response with CV updates
        """
        try:
            # Initialize model - usando modelo válido
            model = genai.GenerativeModel('gemini-3-pro-preview')
            
            # Construct context for the AI
            history_context = "\n".join([
                f"{msg['role']}: {msg['content']}" 
                for msg in chat_history[-10:] # Keep last 10 messages for context
            ])
            
            # Asegurar UTF-8 encoding
            current_cv_context = json.dumps(cv_data, indent=2, ensure_ascii=False)
            
            prompt = f"""
{AIService.SYSTEM_PROMPT}

Current Target Role: {target_role}

Current CV Data:
{current_cv_context}

Chat History:
{history_context}

User: {user_message}

Respond ONLY in valid JSON format (no markdown blocks):
"""
            
            # Generate response
            response = model.generate_content(prompt)
            
            # Parse JSON response
            text_response = response.text.strip()
            print(f"DEBUG: Gemini Raw Response: {text_response[:200]}")
            
            # Limpiar respuesta de markdown
            text_response = AIService._clean_json_response(text_response)
            
            try:
                ai_data = json.loads(text_response)
            except json.JSONDecodeError as json_err:
                print(f"ERROR: Failed to parse JSON: {json_err}")
                print(f"Attempted to parse: {text_response[:500]}")
                # Fallback response
                return (
                    "Disculpa, tuve un problema procesando mi respuesta. Por favor, intenta de nuevo.",
                    {},
                    False
                )
            
            return (
                ai_data.get("message", "Lo siento, hubo un error procesando tu respuesta."),
                ai_data.get("cv_updates", {}),
                ai_data.get("is_complete", False)
            )
            
        except Exception as e:
            print(f"ERROR calling Gemini: {str(e)}")
            import traceback
            traceback.print_exc()
            # Fallback response in case of error
            return (
                "Disculpa, tuve un problema técnico. ¿Podrías repetir eso?",
                {},
                False
            )
    
    @staticmethod
    def merge_cv_data(current_data: Dict[str, Any], updates: Dict[str, Any]) -> Dict[str, Any]:
        """
        Merge CV updates into current CV data
        """
        merged = current_data.copy()
        
        for key, value in updates.items():
            if key in merged and isinstance(merged[key], dict) and isinstance(value, dict):
                # Merge dictionaries (e.g. personal_info)
                merged[key] = {**merged[key], **value}
            elif key in merged and isinstance(merged[key], list) and isinstance(value, list):
                # For lists (experience, education), we append new items or update if logic allows
                # For simplicity in this v1, we'll extend the list
                # A smarter AI would handle updates/replacements via ID or index
                # Here we assume the AI sends the *new* item to add
                merged[key].extend(value)
            else:
                # Replace value or create new key
                merged[key] = value
        
        return merged