This One's a Classic

This is my first deployment in Azure App Service: A simple to-do list. The classic first project for anyone learning to make apps. I utilize three different Azure services in this project:
1. Azure App Service
2. Azure Cosmos DB
3. GitHub Actions

This was a good way to refamiliarize myself with Git, Python, and VS Code on top of learning how to practically use Azure services in my studies for upcoming certifications. 

I started out by configuring my dev environment using Python 3.14 in VS Code, creating the app.py and index.html files, and running locally. I ran into some issues with Flask but all we needed to do to resolve was change the interpreter. After verifying that the application worked I started working on my first deployment in Azure. 

My first attempt was to use the Azure App Service extension in VS Code, but I kept running into issues standing up the web app... It looked to be a subscription issue. I figured I would give it a go in the GUI instead. When switching over I realized that this Web App couldn't be createed using the Free pricing plan; this was the only thing blocking deployment through VS Code! Once I upped it to Basic we were off to the races. 

After creating the Web app it was time for deployment! I authorized the sign in and as soon as I tried to save I ran into an authentication error. It turns out my Github password from a decade ago no longer meets the password requirements. Who would've guessed? After a quick password reset it was back to work. The app was now live at https://toratasks-e6dseshde0erezf3.westus3-01.azurewebsites.net/ 

I needed to configure the app.py file to use Cosmos DB instead of memory now. Key changes from the in-memory version: task IDs are now UUID strings instead of counting integers, and each route talks to Cosmos DB instead of a Python list. Created a NoSql Cosmos DB in the Azure GUI. Threw my credentials into an .env file and ran locally to test. On success, moved to commit the changes to app.py. On trying to run in Azure I immediately encountered an error. Fumbled around for a while to see that, of course, that .env file wasn't included (as it shouldn't have been). Went into the settings in the GUI and added both the COSMOS_ENDPOINT and COSMOS_KEY as Environment Variables. Quickly learning the value of peer review here. Thank god Claude has my back. Will return to replace the account key with a managed identity. 
