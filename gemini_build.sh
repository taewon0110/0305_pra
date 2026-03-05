python main.py --input_json qa.json \
  --output_json qa_with_preds.json \
  --db_dir .\chroma_db \
  --web_url "https://www.work24.go.kr/hr/a/a/3100/selectTracseDetl1.do?tracseId=AIG20250000501722&tracseTme=2&cstmConsTme=&crseTracseSe=C0061&trainstCstmrId=500020060638&tracseReqstsCd=&focusId=" \
  --pdf_path ".\modularization_answer\(주)문화방송_세부계획서.pdf" \
  --llm_provider gemini \
  --gemini_model "gemini-3-flash-preview" \
  --clean_text