# 🎮 LoreCraft Ecosystem MVP

**LoreCraft** is a prototype gaming ecosystem connecting **Players** (who consume content) and **Creators** (who build content using AI tools).

This MVP (Minimum Viable Product) was developed to demonstrate the technical feasibility of the **LoreCraft Business Plan**, presented at **University of Pavia**. It showcases a decoupled architecture separating the user interface from the logic/database layer.

## 🚀 Key Features

### 🔐 Authentication & Roles
- **Secure Signup/Login:** Role-based access control (RBAC) separating "Player" and "Creator" accounts.
- **Session Management:** Persistent login states using Streamlit Session State.

### 🎮 Player Ecosystem
- **Game Library:** Browse and access platform-exclusive titles.
- **Subscription System:** Tiered subscription logic (Base vs. Student) with price simulation.
- **Dashboard:** Personalized view of active plans and game library.

### 🛠️ Creator Studio
- **AI Game Director:** A text-to-prototype simulation where creators input prompts to generate game assets.
- **Asset Marketplace:** A fully functional UI for tracking sales, uploading assets (`.obj`, `.fbx`), and managing earnings.
- **Analytics:** Real-time tracking of credits and marketplace revenue.

## 🏗️ Architecture

The project follows a micro-service inspired architecture using **FastAPI** for the backend and **Streamlit** for the frontend.

```mermaid
graph LR
    User((User)) -->|Browser| Frontend[Streamlit UI :8501]
    Frontend -->|HTTP Requests| Backend[FastAPI Server :8000]
    Backend -->|Logic| Database[(In-Memory DB)]
```
- Frontend (main_ui.py): Handles UI rendering, user input, and session state.

- Backend (main_api.py): Handles business logic, data persistence (in-memory), and authentication.

## 📊 Business Documentation
* 📄 **[Read Business Plan](docs/LoreCraft_Business_Plan.pdf)**
* 📈 **[View Presentation Slides](docs/Presentation_Slides.pdf)**

## 📦 Installation
1. Clone the repository:
```bash
git clone [https://github.com/Erfan-Hosseini/lorecraft-mvp.git](https://github.com/Erfan-Hosseini/lorecraft-mvp.git)
cd lorecraft-mvp
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Setup Assets: Ensure you have an images/ folder in the root directory containing:

- play.jpg

- studio.jpg

- market.jpg

## ▶️ Usage Guide
Because this project separates Frontend and Backend, you must run two terminals simultaneously.

**Terminal 1: Start the API**

This powers the database and logic.
```bash
uvicorn main_api:app --reload
```
***Terminal 2: Start the UI***

This launches the web interface.
```bash
streamlit run main_ui.py
```
The app will open in your browser at http://localhost:8501

## 🔮 Future Roadmap
- [ ] Connect to a persistent database (PostgreSQL/SQLite).

- [ ] Integrate actual OpenAI API for the "Game Director".

- [ ] Implement Stripe API for real payment processing.

- [ ] Add 3D model viewer for the Marketplace.

## 📝 License
This project is for educational purposes as part of a Business Plan presentation at the University of Pavia.