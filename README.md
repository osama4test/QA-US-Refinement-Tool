# QA US Refinement Tool

An AI-powered QA refinement tool that analyzes Azure DevOps user stories and generates structured QA insights.

---

## 📁 Project Structure

qa-ai-tool-master/
│
├── app/
│ ├── main.py
│ ├── devops_client.py
│ ├── ai_analyzer.py
│ └── utils.py
│
├── .env
├── requirements.txt
└── README.md


---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

git clone <your-repo-url>
cd qa-ai-tool-master


---

### 2️⃣ Create Virtual Environment (Recommended)

python -m venv venv
venv\Scripts\activate # Windows


---

### 3️⃣ Install Dependencies

pip install -r requirements.txt


---

### 4️⃣ Create `.env` File

Create a file named:

In the **project root** (NOT inside `app/`)

Add the following:

OPENAI_API_KEY=your_openai_api_key_here
AZURE_DEVOPS_PAT=your_azure_devops_pat_here


---

## 🔐 How To Create Azure DevOps PAT

1. Go to **Azure DevOps**
2. Click **Profile** (top right)
3. Select **Personal Access Tokens**
4. Click **New Token**
5. Set permissions:

✔ Work Items → Read
✔ Project and Team → Read


6. Copy the token and paste it into your `.env` file

---

## ▶️ How To Run

From the root folder:

python -m app.main

You will be prompted:

Enter Azure DevOps work item URL:

Paste your work item URL in this format:

https://dev.azure.com/{org}/{project}/_workitems/edit/{id}

---

## 🚀 Example

https://dev.azure.com/my-org/my-project/_workitems/edit/12345


---

## 🛠 Requirements

- Python 3.9+
- Azure DevOps Access
- OpenAI API Key
