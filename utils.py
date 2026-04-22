import streamlit as st
from transformers import pipeline, AutoModelForSeq2SeqLM, AutoTokenizer

@st.cache_resource
def load_asr_model():
    print("Loading ASR model (Whisper Small)...")
    return pipeline(
        "automatic-speech-recognition",
        model="openai/whisper-small",
        device=-1
    )

@st.cache_resource
def load_summarizer_resources():
    # Switching to a specialized meeting summary model as requested
    print("Loading specialized Meeting Summary model (knkarthick/MEETING_SUMMARY)...")
    model = AutoModelForSeq2SeqLM.from_pretrained("knkarthick/MEETING_SUMMARY")
    tokenizer = AutoTokenizer.from_pretrained("knkarthick/MEETING_SUMMARY")
    return model, tokenizer

def transcribe_audio(audio_path):
    """Convert audio to text"""
    asr = load_asr_model()
    result = asr(audio_path, return_timestamps=True)
    return result["text"]

def generate_mom(transcript):
    """Generate structured Minutes of Meeting using BART"""
    model, tokenizer = load_summarizer_resources()
    
    # Just the raw transcript works best for this specific model
    inputs = tokenizer(
        transcript, 
        return_tensors="pt", 
        truncation=True, 
        max_length=1024
    )
    
    outputs = model.generate(
        **inputs, 
        max_length=400, 
        min_length=100,      # Meeting models need space to list the grants
        num_beams=4,
        no_repeat_ngram_size=3,
        repetition_penalty=1.2, # Balanced for BART
        length_penalty=2.0,     # Encourages a slightly longer, more detailed summary
        early_stopping=True
    )
    
    return tokenizer.decode(outputs[0], skip_special_tokens=True)