from flask import Flask, render_template
import os
import platform
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    # Obtener información del sistema
    user = os.getenv('USER')
    hostname = platform.node()
    os_name = platform.system()
    os_version = platform.release()
    current_date = datetime.now().strftime('%Y-%m-%d')
    current_time = datetime.now().strftime('%H:%M:%S')
    current_path = os.getcwd()

    system_info = {
        'user': user,
        'hostname': hostname,
        'os_name': os_name,
        'os_version': os_version,
        'date': current_date,
        'time': current_time,
        'path': current_path
    }

    return render_template('index.html', info=system_info)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
