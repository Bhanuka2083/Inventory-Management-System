# from Project import creat_app
# from datetime import timedelta

# if __name__ == "__main__":
#     app = creat_app()
#     app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(minutes=10)
#     app.run(debug=True, port='5500')

from Project import creat_app
from datetime import timedelta

# Define the app at the top level so Gunicorn can find it
app = creat_app()
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(minutes=10)

if __name__ == "__main__":
    # This only runs when you type 'python app.py' locally
    app.run(debug=True, port=5500)