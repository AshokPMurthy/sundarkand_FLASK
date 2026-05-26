
Building Websites With Flask - Python and Flask #1
    https://www.youtube.com/watch?v=2e4STDACVA8&t=128s

How To Use Owl Carousel with Bootstrap 5 in 2023 | @swapnilcodes
    https://www.youtube.com/watch?v=ILNd6j2FgYQ&t=6s
      
   In Git Bash
    cd ~/Documents/VSCode/FlaskApps/sundarkand_flask
    mkdir sundarkand_flask
    cd sundarkand_flask
        python -m venv virtual
        source virtual/bin/activate
        pip install Flask Flask-SQLAlchemy gunicorn

        # check if the above installs took place
        pip show Flask Flask-SQLAlchemy gunicorn

        pip freeze > requirements.txt # (A list of your project dependencies. MUST include flask and gunicorn).

    code  (to bring up VS-Code)
        create "app.py"

    export FLASK_APP=app.py

    Run flask using command line:
    ------------------------------
    flask run --debug
        Display your website: http://127.0.0.1:5000 


    Run flask using GUNICORN on command line:
    ----------------=========-----------------
    gunicorn --bind 127.0.0.1:5000 app:app
        Display your website: http://127.0.0.1:5000


    # Seed the database in the Bash Shell
    flask shell

    >>> from app import db, Chapter, Translation 
    >>> exit();
    

Step 2: Deploy Using the Azure CLI
----------------------------------
Open your terminal in Linux Mint and follow these streamlined commands: 
    1. Login to Azure
        az login => This will open a browser window for you to log into your Azure account.

    2. Deploy the application:
        Navigate to your Flask project folder and run:
          az webapp up --name sundarkandflask --resource-group appsvc_linux_westcentralus --runtime "PYTHON|3.14" --sku B1

          This single command automatically creates a resource group, 
          a Linux App Service plan, packages your code, 
          installs your dependencies from requirements.txt, and deploys your app

    3. You should see these results: (after about 2 minutes)
    {
    "URL": "http://sundarkandflask.azurewebsites.net",
    "appserviceplan": "apm_the_dba_asp_4668",
    "location": "canadacentral",
    "name": "sundarkandflask",
    "os": "Linux",
    "resourcegroup": "appsvc_linux_westcentralus",
    "runtime_version": "PYTHON|3.14",
    "runtime_version_detected": "-",
    "sku": "BASIC",
    "src_path": "//home//apmurthy//Documents//VSCode//FlaskApps//sundarkand_flask"
    }
 
    4. Start your Azure Web Site at:
        http://sundarkandflask.azurewebsites.net

