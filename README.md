# 📚 Literature Review Assistant using AutoGen  

An **AI-powered Literature Review Assistant** built with [AutoGen](https://microsoft.github.io/autogen/), designed to simplify the process of finding, summarizing, and organizing research papers.  
It uses **multi-agent coordination** to search, summarize, and generate structured insights for academic literature — all through an interactive **Streamlit UI**.  

---

## 🚀 Key Features  

✅ **Multi-Agent Collaboration** – Uses AutoGen agents for search, summarization, and synthesis  
✅ **Automated Literature Search** – Retrieves relevant papers and articles from online sources  
✅ **AI-Powered Summaries** – Generates clear, concise summaries and highlights contributions  
✅ **Interactive UI** – Streamlit-based interface for real-time query refinement  
✅ **Customizable Workflows** – Easily modify prompts, agents, and termination logic  

---

## 🏗️ Architecture  

3️⃣ Configure Environment

Create a .env file and add your keys:
OPENAI_API_KEY=your_api_key_here

▶️ Running the App

To launch the Streamlit interface:

streamlit run streamlit_app.py


Backend can also be run directly for debugging:

python main.py

# 🖥️ Usage

✅Open Streamlit in your browser

✅Enter a research question/topic

✅Wait as agents search and summarize relevant literature

✅Review results and refine queries as needed

(Optional) Export summaries as structured text or markdown

# 🛠️ Configuration & Customization

Agent Prompts: Modify in autogen_backend.py for custom behaviors

Search Tools: Extend with new APIs (arXiv, Semantic Scholar, PubMed)

LLM Models: Swap in different models (GPT-4, Gemini Pro, Groq LLMs)

Output Format: Customize structured output (JSON, CSV, Markdown)

# 📈 Future Improvements

📑 PDF parsing for uploaded papers

🔎 More advanced filtering (year, journal, citations)

📊 Auto-generated summary tables & visualizations

# 🧠 Knowledge graph of related research
OpenAI / Gemini / Groq (whichever LLM you configure)

# Project Images - 
<img width="1911" height="1023" alt="image" src="https://github.com/user-attachments/assets/497010f6-427b-49f6-ba82-118040693e57" />

<img width="1385" height="881" alt="image" src="https://github.com/user-attachments/assets/3a414b74-dd99-4cc9-a745-a0c6c7b5baf2" />

<img width="1918" height="1001" alt="image" src="https://github.com/user-attachments/assets/e49edf2f-abba-43c6-89dc-ff7386890406" />

<img width="1912" height="833" alt="image" src="https://github.com/user-attachments/assets/5a0805cf-06f4-494d-953e-c26ee2990833" />
