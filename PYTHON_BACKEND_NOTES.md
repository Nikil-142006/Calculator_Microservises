# Python Backend Practice – Learning Notes

A beginner-friendly revision guide covering Python modules, packages, virtual environments, third-party libraries, FastAPI, Pydantic, Requests, and Paramiko.

---

## Learning Approach

- The linked calculator project is a reference for the concepts and beginner-friendly approach, not code to copy.
- This project will use original code and retain the requested five applications, their own virtual environments, and the shared calculator package.

---

## Project Overview

We are building **five independent FastAPI backend applications** inside `c:\Backend\Class-1`:

| App | Folder | Port | Purpose |
| --- | --- | --- | --- |
| BE App 1 | `app1_addition` | `8001` | Addition API |
| BE App 2 | `app2_subtraction` | `8002` | Subtraction API |
| BE App 3 | `app3_multiplication` | `8003` | Multiplication API |
| BE App 4 | `app4_division` | `8004` | Division API |
| BE App 5 | `app5_main` | `8005` | Main API that calls Apps 1–4 using `requests` |

All four math apps reuse a shared custom Python package named `calculator/`.

---

## Phase 1: Project Folder Structure & First Virtual Environment

### 1. What We Did
- Inspected the workspace and confirmed that `calculator/` and all five app folders already exist.
- Prepared five separate virtual environments, one per backend application. Verify or create them with the commands below.
- Added `.gitignore` rules so virtual environments and Python cache files do not clutter the project.

### 2. Concepts Learned
- **Project Layout**: Keeping each backend service in its own folder makes it easy to isolate dependencies, configuration, and code.
- **Virtual Environment (`venv`)**: An isolated folder that contains its own Python interpreter and its own installed packages.
  - *Why use it?* Different projects may need different versions of the same library. Using separate virtual environments prevents version conflicts and keeps the global Python installation clean.
- **Activation & Deactivation**:
  - *Activating* a virtual environment tells your current terminal session to use that environment's `python` and `pip`. You will see `(venv)` at the start of your PowerShell prompt.
  - *Deactivating* returns the terminal to the global Python installation.

### 3. Commands Used (Windows PowerShell)

Run these commands from `c:\Backend\Class-1`. The folder-creation command is safe to repeat and preserves existing folders.

```powershell
# Check Python version
python --version

# Ensure the project folders exist
New-Item -ItemType Directory -Force -Path calculator, app1_addition, app2_subtraction, app3_multiplication, app4_division, app5_main

# Create the first virtual environment for App 1
python -m venv app1_addition\venv

# Activate the virtual environment
.\app1_addition\venv\Scripts\Activate.ps1

# Verify which Python is active
Get-Command python | Select-Object Source

# Check currently installed packages
python -m pip list

# Deactivate the virtual environment (when done)
deactivate
```

### 4. Important Code Snippets
```powershell
python -m venv app1_addition\venv
.\app1_addition\venv\Scripts\Activate.ps1
python -m pip install -r app1_addition\requirements.txt
deactivate
```

### 5. Explanation of How the Code/Setup Works
- `python -m venv app1_addition\venv` runs Python's built-in `venv` module (`-m venv`) and creates a self-contained environment inside `app1_addition\venv`.
- `.\app1_addition\venv\Scripts\Activate.ps1` runs the PowerShell activation script inside the `venv\Scripts\` folder.
- `python -m pip list` shows packages installed in the active environment. A new environment includes `pip`; other bootstrap packages can vary by Python version.
- `python -m pip install -r ...\requirements.txt` installs only the packages declared for that app.

### 6. Testing Performed and Results
- Confirmed the six project folders exist.
- Created all five app-specific virtual environments and installed each app's requirements successfully. API and unit test results are recorded in Phase 5.

### 7. Common Errors and Their Solutions

| Error | Cause | Solution |
| --- | --- | --- |
| `Activate.ps1 cannot be loaded because running scripts is disabled on this system.` | Windows PowerShell execution policy blocks local scripts by default. | For this terminal only, run `Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process`, then retry activation. |
| `'python' is not recognized as the name of a cmdlet...` | Python is not added to the Windows `PATH`. | Reinstall Python with **"Add Python to PATH"** checked, or try using `py --version` / `py -m venv app1_addition\venv`. |
| Accidentally installing packages globally | Forgot to activate `venv` before running `pip install`. | Always check for `(venv)` in the prompt before running `pip install`. |

---

## Phase 2: Calculator Modules and Package

### 1. What We Did
- Created four focused arithmetic modules under `calculator/`.
- Re-exported the four functions from `calculator/__init__.py` so an app can use a short package import.
- Added a small standard-library `unittest` suite in `test_calculator.py`.

### 2. Concepts Learned
- A **module** is one Python file that contains related code, such as `addition.py`.
- A **package** is a directory of Python modules. In this project, `calculator/` is the package.
- `__init__.py` marks the directory as a package and controls convenient package-level imports. It re-exports `add`, `subtract`, `multiply`, and `divide`.
- Import a function with `from calculator import add`; then call `add(2, 3)`.

### 3. Commands Used
```powershell
# Run the package tests with Python's built-in test runner
python -m unittest -v test_calculator

# Try a package import directly
python -c "from calculator import add; print(add(2, 3))"
```

### 4. Important Code Snippets
```python
# calculator/__init__.py
from .addition import add
from .division import divide
from .multiplication import multiply
from .subtraction import subtract

# app1_addition/main.py
from calculator import add
```

### 5. Explanation
- The leading dot in `.addition` means “import from this same package.”
- The app imports the reusable function instead of copying arithmetic logic into its route.
- Division raises a clear `ValueError` for a zero divisor. The division API translates it into an HTTP 400 response.

### 6. Testing Performed and Results
- Five unit tests cover all four operations and division by zero. Run them using the command above.

### 7. Common Errors and Their Solutions
| Error | Cause | Solution |
| --- | --- | --- |
| `ModuleNotFoundError: No module named 'calculator'` | Python was started with a working directory that does not contain the project root. | Run commands from `C:\Backend\Class-1`; this is also where the Uvicorn commands below are run. |
| `ImportError` for an operation | The function was renamed or not exported from `__init__.py`. | Check the module function name and the matching import/export. |

---

## Phase 3: Four Arithmetic APIs

### 1. What We Did
- Created four independent FastAPI applications: addition, subtraction, multiplication, and division.
- Each app exposes `GET /health` and `POST /calculate`.
- Each `POST /calculate` accepts an integer pair validated by a Pydantic model.
- The division API returns HTTP 400 for division by zero.

### 2. Concepts Learned
- **FastAPI** maps Python functions to HTTP endpoints using decorators such as `@app.post`.
- **Pydantic** checks request data against a model before the endpoint function runs.
- An invalid request body returns HTTP 422 with validation details.
- Swagger UI is generated automatically at `/docs`.

### 3. Commands Used
Run each app in its own PowerShell window from the project root. Activate the corresponding environment first:
```powershell
.\app1_addition\venv\Scripts\Activate.ps1
python -m uvicorn app1_addition.main:app --reload --port 8001
```
Use the corresponding app path and port for the other three:
```powershell
python -m uvicorn app2_subtraction.main:app --reload --port 8002
python -m uvicorn app3_multiplication.main:app --reload --port 8003
python -m uvicorn app4_division.main:app --reload --port 8004
```
Each command must run with that app's own venv activated. Open `http://127.0.0.1:8001/docs` (replace the port for each app).

### 4. Important Code Snippets
```python
class CalculationRequest(BaseModel):
    a: int
    b: int


@app.post("/calculate")
def calculate(data: CalculationRequest):
    return {"result": add(data.a, data.b)}
```

### 5. Explanation
- A request body such as `{"a": 8, "b": 2}` is parsed into a `CalculationRequest` object.
- The route calls the package's math function and returns a JSON result.
- Division-by-zero errors are caught and returned to the caller as `{"detail":"Cannot divide by zero."}` with status 400.

### 6. Testing Performed and Results
- Use each app's Swagger page and try the examples in the testing checklist near the end of these notes.

### 7. Common Errors and Their Solutions
| Error | Cause | Solution |
| --- | --- | --- |
| Address/port already in use | Another app or process uses that port. | Stop the existing server with `Ctrl+C`, or check that each app uses its assigned port. |
| `ModuleNotFoundError: calculator` | Uvicorn was started outside the project root. | Change directory to `C:\Backend\Class-1` before starting Uvicorn. |
| HTTP 422 | The request body is missing `a`/`b` or either value is not an integer. | Send both integer fields in JSON. |

---

## Phase 4: Main API and Requests

### 1. What We Did
- Created App 5, which accepts an operation and sends an HTTP POST request to the matching arithmetic API.
- Added a five-second timeout and returns HTTP 502 if an arithmetic service cannot complete the request.

### 2. Concepts Learned
- **Requests** is a third-party Python library for making HTTP calls from Python code.
- The main app uses `requests.post(...)` just like an API client.
- The downstream app must be running for its operation to work.
- A timeout prevents the main request from waiting forever when an arithmetic app is unavailable.

### 3. Commands Used
In another PowerShell window, activate App 5's environment and start its server:
```powershell
.\app5_main\venv\Scripts\Activate.ps1
python -m uvicorn app5_main.main:app --reload --port 8005
```
Open `http://127.0.0.1:8005/docs` to try the combined API.

### 4. Important Code Snippets
```python
response = requests.post(
    "http://127.0.0.1:8001/calculate",
    json=data.model_dump(),
    timeout=5,
)
response.raise_for_status()
return response.json()
```

### 5. Explanation
- `json=...` converts the Python request data to JSON and sends it in the HTTP request body.
- `raise_for_status()` treats an upstream HTTP error as a failed request.
- `response.json()` decodes the arithmetic app's JSON result.

### 6. Testing Performed and Results
- Call each operation through App 5 after starting Apps 1–4; expected examples are in the testing checklist.

### 7. Common Errors and Their Solutions
| Error | Cause | Solution |
| --- | --- | --- |
| HTTP 502 from App 5 | The selected arithmetic app is stopped or did not return a successful response. | Start/check that app on its assigned port, then retry. |
| HTTP 422 from App 5 | Operation name is not one of `add`, `subtract`, `multiply`, or `divide`, or request data is invalid. | Use the exact operation name and send integer `a` and `b`. |
| Requests connection error | Wrong URL/port or upstream app is not running. | Confirm each Uvicorn process is running on its expected port. |

---

## Phase 5: Environments, Installation, and End-to-End Testing

### 1. What We Did
- Added a `requirements.txt` per app so each venv has only the libraries it needs.
- Apps 1–4 install FastAPI, Uvicorn, and Pydantic; App 5 additionally installs Requests.
- Paramiko is not installed because this project does not make SSH connections. It is useful for a separate SSH lesson, not for the HTTP API task.

### 2. Create and Install Dependencies
Run once from the project root (use `py` instead of `python` if that is how Python is installed):
```powershell
python -m venv app1_addition\venv
python -m venv app2_subtraction\venv
python -m venv app3_multiplication\venv
python -m venv app4_division\venv
python -m venv app5_main\venv

app1_addition\venv\Scripts\python.exe -m pip install -r app1_addition\requirements.txt
app2_subtraction\venv\Scripts\python.exe -m pip install -r app2_subtraction\requirements.txt
app3_multiplication\venv\Scripts\python.exe -m pip install -r app3_multiplication\requirements.txt
app4_division\venv\Scripts\python.exe -m pip install -r app4_division\requirements.txt
app5_main\venv\Scripts\python.exe -m pip install -r app5_main\requirements.txt
```
The commands create independent `venv` folders; each direct `python.exe` path ensures installation goes into the intended app environment.

### 3. Activate, Inspect, and Deactivate
Repeat with the relevant app folder in its own PowerShell window:
```powershell
.\app1_addition\venv\Scripts\Activate.ps1
Get-Command python | Select-Object Source
python -m pip list
deactivate
```

### 4. Run All Five APIs Together
Open five PowerShell windows at `C:\Backend\Class-1`, activate a different app venv in each, then start:
```powershell
python -m uvicorn app1_addition.main:app --reload --port 8001
python -m uvicorn app2_subtraction.main:app --reload --port 8002
python -m uvicorn app3_multiplication.main:app --reload --port 8003
python -m uvicorn app4_division.main:app --reload --port 8004
python -m uvicorn app5_main.main:app --reload --port 8005
```
Stop a server with `Ctrl+C` in its PowerShell window. Swagger UIs are at `http://127.0.0.1:8001/docs` through `http://127.0.0.1:8005/docs`.

### 5. API Test Cases and Expected Results
In the Swagger UI, use `POST /calculate` on Apps 1–4 and send `{"a": 12, "b": 3}`:

| App | Expected result |
| --- | --- |
| Addition | `15` |
| Subtraction | `9` |
| Multiplication | `36` |
| Division | `4.0` |

For App 5, use `POST /calculate/add` with the same body; it should return the addition API's JSON response with result `15`. Also test `/calculate/subtract`, `/calculate/multiply`, and `/calculate/divide`.

For validation tests, submit `{"a":"not a number","b":3}` and expect HTTP 422. On App 4 use `{"a":12,"b":0}` and expect HTTP 400. App 5's `/calculate/divide` with zero also returns HTTP 400 and passes through the division service's error detail. If an arithmetic app cannot be reached, App 5 returns HTTP 502.

Run the standalone calculator tests from the project root:
```powershell
app1_addition\venv\Scripts\python.exe -m unittest -v test_calculator
```

### 6. Installation and Test Results
- Installed dependencies in all five app-specific environments successfully.
- Ran `test_calculator.py`: **5 tests passed**.
- Started all five FastAPI apps together and checked their health endpoints.
- Checked the four arithmetic APIs and all four App 5 proxy operations: `12 + 3 = 15`, `12 - 3 = 9`, `12 * 3 = 36`, and `12 / 3 = 4.0`.
- Checked invalid numeric input: HTTP 422. Checked division by zero directly on App 4: HTTP 400. App 5 passes that upstream HTTP 400 and its error detail to the client; an unreachable service returns HTTP 502.
- Servers were stopped after verification. Use Swagger UI at each `/docs` endpoint to repeat the checks interactively.

### 7. Common Errors and Their Solutions
| Error | Cause | Solution |
| --- | --- | --- |
| `pip` installs into the wrong place | The wrong environment was active. | Use the direct `appN...\venv\Scripts\python.exe -m pip ...` command shown above. |
| PowerShell cannot activate a venv | Execution policy blocks the activation script. | Run `Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process` in that terminal, then activate again. |
| App 5 fails but the math APIs work | One of the downstream URLs is unavailable. | Check that the corresponding App 1–4 server is still running on its assigned port. |

---

## Phase 6: Run All Applications with Docker Compose

### 1. What We Did
- Added a Dockerfile for each backend app and a root `compose.yaml` to build and run all five together.
- Adapted the provided single-app Dockerfile pattern for this repository's multi-folder layout: all backend images use `python:3.12-slim`, set Python/Pip runtime environment variables, and install the matching app's `requirements.txt`.
- Made all five backend Dockerfiles multi-stage: a `builder` stage installs dependencies under `/install`, and the smaller `runtime` stage copies only those installed packages and the app source. The React frontend Dockerfile was already multi-stage.
- Since the Compose build context is the repository root, each backend Dockerfile copies its own app folder; Apps 1–4 also copy the shared `calculator/` package.
- Uvicorn imports the nested module, for example `app1_addition.main:app`, rather than `main:app`.
- Added `.dockerignore` to keep local virtual environments, caches, and editor/Git metadata out of the image build context.
- Configured App 5 to read its downstream URLs from environment variables. Local development defaults remain `127.0.0.1`; Compose supplies container DNS names.
- Containers listen on port 8000 internally; Compose maps them to the familiar host ports 8001–8005.
- Dockerfiles run the app as UID/GID 10001 (`nikhil`), keep copied application files owned by root and read-only, and define a `/health` container health check.
- The builder stage is not included in the final runtime image, so build-only files do not carry over.

### 2. Concepts Learned
- A Docker **image** packages an app and its Python dependencies; a **container** is a running instance of that image.
- Each Dockerfile uses its own app requirements and copies the shared calculator package where required.
- Compose creates a shared network. App 5 reaches the other services by Compose service name, not by `localhost`.
- The host port is the port you open in a browser; the container port is where Uvicorn listens inside that container.

### 3. Commands Used
Start Docker Desktop and make sure its Linux engine is running. Then from the project root:
```powershell
docker compose config
docker compose up --build
```
Open `http://127.0.0.1:8001/docs` through `http://127.0.0.1:8005/docs`. Stop the foreground Compose run with `Ctrl+C`, then clean up containers with:
```powershell
docker compose down
```
To run in the background, use `docker compose up --build -d`, and later stop it with `docker compose down`.

### 4. Important Code Snippets
```yaml
app5_main:
  environment:
    ADDITION_SERVICE_URL: http://app1_addition:8000/calculate
```
```python
os.environ.get(
    "ADDITION_SERVICE_URL",
    "http://127.0.0.1:8001/calculate",
)
```

### 5. Explanation
- The environment variable lets the same App 5 code work both locally and in containers.
- Inside a container, `127.0.0.1` points to that same container. Compose DNS name `app1_addition` routes App 5 to the addition container.
- `docker compose up --build` builds all images and starts every app; published ports expose the APIs on the host.

### 6. Testing Performed and Results
- `docker compose config` succeeded and confirmed the services, host-port mappings 8001–8005, and App 5's Compose service URLs.
- Calculator unit tests passed again: **5 tests passed**.
- All six images (five APIs and the React frontend) built successfully.
- Each backend image was started without publishing host ports; all five `/health` checks reported healthy, and all ran as UID/GID `10001:10001`.
- Full-stack host-port testing was blocked because unrelated containers already occupy ports 8001–8003 and 3000. Those containers were left untouched. Use `docker compose ps` and check for port conflicts before starting the full stack.
- Calculator unit tests passed: **5 tests passed**. Repeat the `/docs` and frontend tests from Phase 5 and Phase 7 after ports 3000 and 8001–8005 are available.

### 7. Common Errors and Their Solutions
| Error | Cause | Solution |
| --- | --- | --- |
| Cannot connect to the Docker API / engine pipe not found | Docker Desktop or its Linux engine is stopped. | Start Docker Desktop, wait until the engine is ready, then retry `docker compose config` or `docker compose up --build`. |
| App 5 returns HTTP 502 in Compose | A math container is stopped or its environment URL is incorrect. | Check `docker compose ps` and `docker compose logs app5_main app1_addition app2_subtraction app3_multiplication app4_division`; verify service URLs use Compose names and port 8000. |
| Port is already allocated | A local server or another container uses a published host port. | Stop only processes/containers you own, or change the host-side ports in `compose.yaml`, then retry. |

---

## Phase 7: React User Interface

### 1. What We Did
- Added a small React/Vite application under `frontend/`.
- Added number inputs and buttons for add, subtract, multiply, and divide.
- Connected the browser UI to App 5 at `http://localhost:8005/calculate/{operation}`.
- Added a production Dockerfile that builds the React app and serves it with Nginx on port 80.
- Added a frontend service to `compose.yaml`, published on host port 3000.
- Enabled CORS on App 5 for browser requests from ports 3000 and 5173.

### 2. Concepts Learned
- React components store changing values with state.
- `fetch` sends an HTTP JSON request from the browser to the FastAPI backend.
- A Vite development server and a production Nginx container are separate ways to run the frontend.
- Docker Compose can run the frontend and backend services together on one network.

### 3. Commands Used
```powershell
cd C:\Backend\Class-1
npm install --prefix frontend
npm run build --prefix frontend
npm run dev --prefix frontend

docker compose config
docker compose up --build
```

### 4. Important Code Snippets
```jsx
fetch(`http://localhost:8005/calculate/${operation}`, {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ a: Number(a), b: Number(b) }),
});
```

```yaml
frontend:
  build:
    context: .
    dockerfile: frontend/Dockerfile
  ports:
    - "3000:80"
  depends_on:
    - app5_main
```

### 5. Testing and Remaining Setup
- `docker compose config` was re-run after the frontend service was added and accepted the complete stack.
- Node/npm were not available in the current PowerShell `PATH`, so the local React build remains to be run on a machine with Node.js installed.
- The Dockerfile can install Node dependencies and build the UI without host Node/npm once Docker Desktop is running.

### 6. Common Errors
| Error | Cause | Solution |
| --- | --- | --- |
| `npm is not recognized` | Node.js/npm is not installed or is missing from PATH. | Install Node.js LTS, reopen the terminal, and run `node --version` and `npm --version`. |
| Browser cannot reach App 5 | App 5 is stopped or CORS is blocking the origin. | Start App 5 on port 8005 and confirm the request origin is `http://localhost:3000`. |
| Docker frontend build fails | Docker engine or package download is unavailable. | Start Docker Desktop, wait for the engine, then rerun `docker compose up --build`. |

---

## Phase 8: Python Quality Checks

### 1. What We Did
- Added a GitHub Actions workflow that runs the calculator unit tests, mypy, pylint, Bandit, and pip-audit on pushes and pull requests.
- Configured mypy and pylint in the root `pyproject.toml` to check the shared calculator package, all five services, and the existing unit tests.
- Audited each service's `requirements.txt` so dependency findings identify the affected service.
- Added the four check tools to `requirements-dev.txt`; runtime service dependencies remain in their existing requirements files.

### 2. Run Locally
From the repository root in PowerShell:
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt -r app1_addition\requirements.txt -r app5_main\requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -v
.\.venv\Scripts\python.exe -m mypy
.\.venv\Scripts\python.exe -m pylint calculator\__init__.py calculator\addition.py calculator\subtraction.py calculator\multiplication.py calculator\division.py app1_addition\main.py app2_subtraction\main.py app3_multiplication\main.py app4_division\main.py app5_main\main.py test_calculator.py
.\.venv\Scripts\python.exe -m bandit calculator\__init__.py calculator\addition.py calculator\subtraction.py calculator\multiplication.py calculator\division.py app1_addition\main.py app2_subtraction\main.py app3_multiplication\main.py app4_division\main.py app5_main\main.py
Get-ChildItem app*\requirements.txt | ForEach-Object { .\.venv\Scripts\pip-audit.exe -r $_.FullName }
```

The GitHub Actions workflow runs the same checks automatically for pushes and pull requests.
