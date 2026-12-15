mkdir chess_platform && cd chess_platform
# copy all files as shown above
python -m venv venv
source venv/bin/activate       # windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py