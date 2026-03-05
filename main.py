# from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List, Union

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

from db import build_or_extend_vector_db, make_text_splitter, format_docs
from models import build_llm


# 프롬프트 템플릿을 설정하세요.


JsonType = Union[Dict[str, Any], List[Dict[str, Any]]]

def _read_json(path: Path) -> JsonType:
    # json 파일을 읽는 부분을 구현하세요.


def _write_json(path: Path, data: JsonType) -> None:
    # json 파일을 쓰는 부분을 구현하세요.


def _iter_items(data: JsonType) -> List[Dict[str, Any]]:
    """
    Accept either:
      1) list[dict]   -> returned as-is
      2) dict with key "items" (common pattern) -> dict["items"]
      3) single dict  -> [dict]
    """
    if isinstance(data, list):
        return data
    if isinstance(data, dict) and isinstance(data.get("items"), list):
        return data["items"]
    if isinstance(data, dict):
        return [data]
    raise TypeError("Unsupported JSON format. Expect list[dict] or dict.")


def _get_question(item: Dict[str, Any], key_candidates: List[str]) -> str:
    for k in key_candidates:
        v = item.get(k)
        if isinstance(v, str) and v.strip():
            return v.strip()
    raise KeyError(f"Question not found. Tried keys: {key_candidates}")


def build_rag_chain(retriever, llm, prompt_text: str):
    # rag chain을 정의하세요.


def parse_args() -> argparse.Namespace:
    # argparse.ArgumentParser를 사용하여 argument를 추가하세요.

    # json 파일 경로 지정


    # db 경로
    # 소스 데이터: web, pdf
    # chunk size 지정
    # chunk overlap 지정

    # Embedding model, device 지정

    # 검색할 문서 개수 지정

    # LLM generator 설정

    # Gemini 모델 설정

    # HuggingFace 모델 설정

    return p.parse_args()


def main() -> None:
    args = parse_args()

    # 데이터 불러오기

    # 프롬프트 템플릿

    # 데이터 수집 및 전처리

    # vector db 구축

    # retriever 구현

    # generator 구현

    # rag chain 정의
    

    for item in items:
        q = _get_question(item, q_keys)
        pred = rag_chain.invoke(q)
        item["predicted_answer"] = pred

    # preserve original top-level structure
    if isinstance(data, dict) and isinstance(data.get("items"), list):
        data["items"] = items
        _write_json(output_path, data)
    elif isinstance(data, list):
        _write_json(output_path, items)
    else:
        _write_json(output_path, items[0])

    print(f"Saved: {output_path}")


if __name__ == "__main__":
    main()
