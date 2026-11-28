from flask import Flask, render_template_string, request, redirect
import sqlite3, os
from datetime import datetime

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('stiar.db')
    conn.execute('CREATE TABLE IF NOT EXISTS reportes (id INTEGER PRIMARY KEY, pc TEXT, nombre TEXT, problema TEXT, fecha TEXT)')
    conn.commit()
    conn.close()
init_db()

HTML = """<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><title>S.T.I.A.R - Fe y Alegría</title><style>body{font-family:Arial;background:#f0f2f5;padding:15px}h1{text-align:center;color:#1a3a5c}.card{background:white;padding:15px;border-radius:12px;margin-bottom:12px;box-shadow:0 2px 5px #ccc}input,select,textarea{width:100%;padding:10px;margin:5px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}button{background:#1a3a5c;color:white;padding:12px;border:none;border-radius:8px;width:100%;font-size:16px}.wa{background:#25D366;color:white;display:block;text-align:center;padding:14px;border-radius:10px;text-decoration:none;font-weight:bold;font-size:18px;margin-top:10px}.pc{font-weight:bold;font-size:18px}.fecha{color:#888;font-size:12px}</style></head><body><h1>🖥️ S.T.I.A.R<br>Fe y Alegría Pariaguán</h1><div class="card"><h2>Reportar Falla</h2><form action="/guardar" method="post"><label>¿Qué PC es?</label><select name="pc"><option>PC 01</option><option>PC 02</option><option>PC 03</option><option>PC 04</option><option>PC 05</option><option>PC 06</option><option>PC 07</option><option>PC 08</option><option>PC 09</option><option>PC 10</option></select><input name="nombre" placeholder="Tu nombre" required><textarea name="problema" placeholder="¿Qué le pasa a la PC?" required></textarea><button>Enviar Reporte</button></form></div><h2>Reportes Activos</h2>{% for r in reportes %}<div class="card"><div class="pc">{{r[1]}} - {{r[3]}}</div><div>Reportado por: {{r[2]}}</div><div class="fecha">{{r[4]}}</div><a class="wa" href="https://wa.me/584249393888?text=Hola%20Jaider%2C%20soy%20{{r[2]}}%20-%20La%20{{r[1]}}%20tiene%20este%20problema%3A%20{{r[3]}}" target="_blank">📱 Avisar a Jaider por WhatsApp</a></div>{% endfor %}</body></html>"""

@app.route('/')
def index():
    conn = sqlite3.connect('stiar.db')
    reportes = conn.execute('SELECT * FROM reportes ORDER BY id DESC').fetchall()
    conn.close()
    return render_template_string(HTML, reportes=reportes)

@app.route('/guardar', methods=['POST'])
def guardar():
    conn = sqlite3.connect('stiar.db')
    conn.execute('INSERT INTO reportes (pc,nombre,problema,fecha) VALUES (?,?,?,?)', (request.form['pc'], request.form['nombre'], request.form['problema'], datetime.now().strftime('%d/%m %H:%M')))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)
