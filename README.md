📁 Project Structure
qa-ai-tool-master/
│
├── app/
│   ├── main.py
│   ├── devops_client.py
│   ├── ai_analyzer.py
│   └── utils.py
│
├── .env
├── requirements.txt
└── README.md

⚙️ Setup Instructions
1️⃣ Clone the Repository
git clone <your-repo-url>
cd qa-ai-tool-master

2️⃣ Create Virtual Environment (Recommended)
python -m venv venv
venv\Scripts\activate   # Windows

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Create .env File

Create a file named:

.env


In the project root (NOT inside app/)

Add:

OPENAI_API_KEY=your_openai_api_key_here
AZURE_DEVOPS_PAT=your_azure_devops_pat_here

🔐 How To Create Azure DevOps PAT

Go to Azure DevOps

Click Profile (top right)

Select Personal Access Tokens

Click New Token

Set permissions:

✔ Work Items → Read
✔ Project and Team → Read

Copy token and paste into .env

▶️ How To Run

From the root folder:

python -m app.main


You will be prompted:

Enter Azure DevOps work item URL:


Paste:

https://dev.azure.com/{org}/{project}/_workitems/edit/{id}