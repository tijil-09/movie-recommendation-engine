# NextPick: run it and put it online

## 1. Run it in VS Code (Windows)
You need Python 3.11 or later, VS Code and Git. Unzip the folder, open it with File > Open Folder,
then open a terminal (Terminal > New Terminal) and run:

    python -m venv .venv
    .venv\Scripts\python -m pip install -r requirements.txt
    .venv\Scripts\python -m streamlit run app.py

The app opens at http://localhost:8501. Press Ctrl+C to stop it.
(On macOS or Linux use `.venv/bin/python` instead of `.venv\Scripts\python`.)

## 2. Upload to GitHub
Create an empty repository named `nextpick-recommender` on github.com (no README), then:

    git init
    git add .
    git commit -m "NextPick movie recommender"
    git branch -M main
    git remote add origin https://github.com/YOUR-USERNAME/nextpick-recommender.git
    git push -u origin main

Check that the `.streamlit` folder is on GitHub. It holds the light theme.

## 3. Make it a live website (free)
1. Sign in at https://share.streamlit.io with GitHub.
2. Click "Create app", then choose that you already have an app.
3. Repository: your repo. Branch: `main`. Main file path: `app.py`.
4. Pick an address, for example `nextpick-tijil`, and click Deploy.
5. Wait a few minutes, then open the link. Later pushes to GitHub update the site.

## 4. Show it off
- Add the live link to the top of README.md.
- Add a screenshot and the link to LinkedIn under Projects.

## If something goes wrong
- `python` not found: reinstall Python and tick "Add Python to PATH".
- `No module named ...`: run the install command in step 1 again.
- Deploy fails: read the logs on the right of the app page. Check that `requirements.txt` is in the repo.

## Interview explanation
Each movie's genres and keywords become a TF-IDF vector (genres counted twice). Cosine similarity
ranks the other movies against the one you picked. It is content-based, so it needs no user ratings,
but it is limited by the small hand-made catalogue.
