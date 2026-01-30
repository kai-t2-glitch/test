import streamlit as st
import os
import subprocess
import tempfile

st.set_page_config(page_title="PPT変換アプリ")
st.title("📂 PPTX to PDF 変換")

uploaded_file = st.file_uploader("PowerPointファイルをアップロード", type=["pptx", "ppt"])

if uploaded_file is not None:
    if st.button("変換開始"):
        with st.spinner("変換中..."):
            with tempfile.TemporaryDirectory() as temp_dir:
                # ファイルを保存
                input_path = os.path.join(temp_dir, uploaded_file.name)
                with open(input_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())

                # LibreOfficeで変換
                cmd = [
                    "libreoffice", "--headless", "--convert-to", "pdf",
                    "--outdir", temp_dir, input_path
                ]
                try:
                    subprocess.run(cmd, check=True, timeout=120)
                    pdf_filename = os.path.splitext(uploaded_file.name)[0] + ".pdf"
                    pdf_path = os.path.join(temp_dir, pdf_filename)
                    
                    if os.path.exists(pdf_path):
                        with open(pdf_path, "rb") as f:
                            st.download_button("⬇️ PDFをダウンロード", f, file_name=pdf_filename)
                        st.success("完了しました！")
                    else:
                        st.error("変換に失敗しました。")
                except Exception as e:
                    st.error(f"エラー: {e}")