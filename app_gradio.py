import os
os.environ["NO_PROXY"] = "localhost, 127.0.0.1, ::1"

import base64
import gradio as gr
from chatbot_graph import ChatBotGraph

# --- 1. 读取背景图片 ---
def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode('utf-8')

# 请确保这里的文件名是你改好的背景图名字
bg_base64 = get_base64_image("background2.jpg")

# --- 2. 编写自定义 CSS (加了 !important 确保样式生效) ---
custom_css = f"""
.gradio-container {{
    background-image: url('data:image/jpeg;base64,{bg_base64}') !important;
    background-size: cover !important;
    background-position: center !important;
    background-attachment: fixed !important;
}}

/* 让聊天框半透明，透出后面的海洋背景 */
.contain, .chatbot {{
    background-color: rgba(255, 255, 255, 0) !important;
}}
"""

# 初始化问答机器人
handler = ChatBotGraph()

def chat_with_bot(message, history):
    return handler.chat_main(message)

# --- 3. 使用 gr.Blocks 包裹 ChatInterface ---
# 把 css 加在 Blocks 这里，这是所有版本都支持的写法！
with gr.Blocks() as demo:
    gr.ChatInterface(
        fn=chat_with_bot,
        title="上呼吸道感染辅助诊疗系统",
        description="请输入您的症状或疾病问题，例如：感冒应该用什么药？"
    )

if __name__ == "__main__":
    demo.launch(css=custom_css)