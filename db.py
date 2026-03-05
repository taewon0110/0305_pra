# -*- coding: utf-8 -*-
"""
db.py
1) web 데이터 로드 (유지)
2) pdf 데이터 로드 (추가)
3) argument로 기존 구축한 db 경로를 넘겨주면 db 확장, 없으면 새 db 구축

This module only deals with:
- loading documents
- splitting
- embedding
- Chroma (persisted) creation/extension
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable, List, Optional

from langchain_community.document_loaders import WebBaseLoader, PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma


_clean_re_ws = re.compile(r"[ \t]+")
_clean_re_nl = re.compile(r"\n{2,}")
_clean_re_tabs = re.compile(r"\t{2,}")


def clean_text_basic(text: str) -> str:
    # 텍스트 클리닝


def make_text_splitter(chunk_size: int = 500, chunk_overlap: int = 100) -> RecursiveCharacterTextSplitter:
    # 데이터 전처리(chunking)


def _load_web_docs(urls: List[str]) -> List:
    # web 데이터 로드


def _load_pdf_docs(pdf_paths: List[str]) -> List:
    # pdf 데이터 로드


def load_documents(
    web_urls: Optional[List[str]] = None,
    pdf_paths: Optional[List[str]] = None,
    clean_text: bool = False,
) -> List:
    # 데이터 유형에 따라 문서 확장


def build_embeddings(model_name: str, device: Optional[str] = None):
    # 임베딩 모델 정의


def build_or_extend_vector_db(
    db_dir: Path,
    web_urls: Optional[List[str]],
    pdf_paths: Optional[List[str]],
    embedding_model_name: str,
    embedding_device: Optional[str],
    text_splitter: RecursiveCharacterTextSplitter,
    clean_text: bool = False,
):
    # vector db 구축 또는 확장



def format_docs(docs: Iterable) -> str:
    # 문서 연결 방식
