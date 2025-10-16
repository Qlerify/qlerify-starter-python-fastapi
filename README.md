# 🚀 Qlerify Starter Python FastAPI

Production-ready FastAPI app template with dynamic router loading.

### Features
- FastAPI framework
- Dynamic router loading from `app.routers`
- Environment-based configuration using Pydantic Settings
- Ready for deployment and extension

### Getting Started

#### 1. Clone the repository
```sh
git clone https://github.com/Qlerify/qlerify-starter-python-fastapi
cd qlerify-starter-python-fastapi
```

#### 2. Create a virtual environment (recommended)
**Windows:**
```cmd
python -m venv .venv
.venv\Scripts\activate
```

**Linux/macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### 3. Install dependencies
```sh
pip install -U pip
pip install -e .
```

#### 4. Configuration
You can set environment variables in a `.env` file at the project root. Example:
```env
APP_NAME=DynamicRouterAPI
APP_VERSION=0.1.0
```

#### 5. Run the app

**Windows:**
```cmd
uvicorn app.main:app --reload
```

**Linux/macOS:**
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

#### 6. Add routers
Add new router modules to `app/routers/` and they will be loaded automatically.

---
For more details, see the code and comments in the template files.