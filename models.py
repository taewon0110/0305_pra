# -*- coding: utf-8 -*-
"""
models.py
Generation model 설정

1) Gemini: langchain_google_genai.ChatGoogleGenerativeAI
2) Hugging Face(Transformers)에서 사용 가능한 generation 모델 추가

Notes
- Gemini API key: 환경변수 GEMINI_API_KEY 사용
- HF 모델은 text-generation pipeline 기반으로 구성
"""

from __future__ import annotations

from typing import Optional

from langchain_google_genai import ChatGoogleGenerativeAI

# Hugging Face generation (Transformers)
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
from langchain_huggingface import HuggingFacePipeline


def build_gemini_llm(model: str = "gemini-3-flash-preview", temperature: float = 0.0):
    # gemini 모델 정의



def build_hf_llm(
    model_id: str,
    temperature: float = 0.0,
    max_new_tokens: int = 256,
    device: Optional[str] = None,
):
    # huggingface 모델 정의


def build_llm(
    provider: str = "gemini",
    temperature: float = 0.0,
    gemini_model: str = "gemini-3-flash-preview",
    hf_model_id: Optional[str] = None,
    hf_device: Optional[str] = None,
    hf_max_new_tokens: int = 256,
):
    # argument에 따라 다른 generator 선택