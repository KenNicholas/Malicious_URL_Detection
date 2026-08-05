While the live web application uses a lightweight Decision Tree model for fast inference, I have also trained and experimented with other models for this dataset, which are extra trees, KNeighbors, and Random Forest. You can explore the alternative models in my Hugging Face repository here: https://huggingface.co/Ken2707/URL_detect_models/tree/main

## How to run locally

### 1. Clone the repository
git clone [https://github.com/YOUR_USERNAME/Malicious_URL_Detection.git](https://github.com/YOUR_USERNAME/OncoCare-CAD-System.git)
cd Malicious_URL_Detection

### 2. Backend Setup (FastAPI)
Open a terminal and navigate to the backend folder:
cd backend
# Create a virtual environment (recommended)
python -m venv env
env\Scripts\activate  # On Windows
# source venv/bin/activate  # On Mac/Linux
# Install dependencies
pip install -r requirements.txt
# Run the server
uvicorn app:app --reload


### 3. Open a new terminal and navigate to the frontend folder, then go to index.html, then go live
The web app will be available at http://127.0.0.1:8000
