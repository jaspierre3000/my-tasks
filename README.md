This One's a Classic
# Tora Tasks

This is my first deployment in Azure App Service: A simple task-list web app built with Python and Flask, deployed on Microsoft Azure with data stored in Cosmos DB.

**Live demo:** (https://toratasks-e6dseshde0erezf3.westus3-01.azurewebsites.net/) *(may be offline to save costs)*

![Screenshot of the app](docs/screenshot.png)

## Features

- Add, complete, and delete tasks
- Tasks persist in a cloud database across restarts
- Automatic redeployment on every push to `main`

## Architecture

```
Browser ──► Azure App Service (Flask + gunicorn) ──► Azure Cosmos DB (NoSQL)
                      ▲
GitHub (main) ──► GitHub Actions ──┘
```

## Tech stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Flask, gunicorn |
| Frontend | HTML, CSS, vanilla JavaScript |
| Database | Azure Cosmos DB for NoSQL |
| Hosting | Azure App Service (Linux) |
| CI/CD | GitHub Actions via App Service Deployment Center |

## Project structure

```
my-tasks/
├── app.py              # Flask app and API routes
├── requirements.txt    # Python dependencies
├── public/
│   └── index.html      # Front end
└── .gitignore
```

## API

| Method | Route | Description |
|---|---|---|
| GET | `/api/tasks` | List all tasks |
| POST | `/api/tasks` | Create a task |
| PATCH | `/api/tasks/<id>` | Toggle complete |
| DELETE | `/api/tasks/<id>` | Delete a task |

## Run locally

1. Clone the repo and create a virtual environment:
   ```bash
   git clone https://github.com/jaspierre3000/my-tasks.git
   cd my-tasks
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Create a `.env` file (see Configuration below).
3. Start the app:
   ```bash
   python app.py
   ```
4. Open http://127.0.0.1:5000.

## Configuration

| Variable | Description |
|---|---|
| `COSMOS_ENDPOINT` | URI of my Cosmos DB account |
| `COSMOS_KEY` | Primary key for the account |

Locally these live in a `.env` file, which is excluded from Git. On Azure they are set as App Service environment variables.

## Deployment

1. Create an App Service (Python, Linux) and a Cosmos DB account.
2. Add the environment variables above in the App Service settings.
3. Set the startup command to `gunicorn --bind=0.0.0.0 app:app`.
4. Connect the repo in **Deployment Center**. Every push to `main` redeploys.

## What I learned

- Hosting a Flask app on App Service and connecting it to a managed database
- Keeping secrets out of source control (`.gitignore`, environment variables)
- Setting up CI/CD with GitHub Actions
- Debugging deployments with log streams, such as a startup failure caused by missing environment variables

## Roadmap

- [ ] Replace the account key with a managed identity
- [ ] Add monitoring with Application Insights
- [ ] Add user sign-in with Microsoft Entra ID
- [ ] Add automated tests

## Stream of consciousness
This was a good way to refamiliarize myself with Git, Python, and VS Code on top of learning how to practically use Azure services in my studies for upcoming certifications. 

I started out by configuring my dev environment using Python 3.14 in VS Code, creating the app.py and index.html files, and running locally. I ran into some issues with Flask but all we needed to do to resolve was change the interpreter. After verifying that the application worked I started working on my first deployment in Azure. 

My first attempt was to use the Azure App Service extension in VS Code, but I kept running into issues standing up the web app... It looked to be a subscription issue. I figured I would give it a go in the GUI instead. When switching over I realized that this Web App couldn't be createed using the Free pricing plan; this was the only thing blocking deployment through VS Code! Once I upped it to Basic we were off to the races. 

After creating the Web app it was time for deployment! I authorized the sign in and as soon as I tried to save I ran into an authentication error. It turns out my Github password from a decade ago no longer meets the password requirements. Who would've guessed? After a quick password reset it was back to work. The app was now live at https://toratasks-e6dseshde0erezf3.westus3-01.azurewebsites.net/ 

I needed to configure the app.py file to use Cosmos DB instead of memory now. Key changes from the in-memory version: task IDs are now UUID strings instead of counting integers, and each route talks to Cosmos DB instead of a Python list. Created a NoSql Cosmos DB in the Azure GUI. Threw my credentials into an .env file and ran locally to test. On success, moved to commit the changes to app.py. On trying to run in Azure I immediately encountered an error. Fumbled around for a while to see that, of course, that .env file wasn't included (as it shouldn't have been). Went into the settings in the GUI and added both the COSMOS_ENDPOINT and COSMOS_KEY as Environment Variables. Quickly learning the value of peer review here. Thank god Claude has my back. Will return to replace the account key with a managed identity. 
