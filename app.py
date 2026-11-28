from flask import Flask, request, render_template_string, redirect
import sqlite3
app = Flask(__name__)
HTML = """<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><style>body{font-family:Arial;background:#f0f2f5;margin:0;padding:15px}.card{background:white;max-width:500px;margin:auto;padding:20px;border-radius:15px;text-align:center;box-shadow:0 2px 10px #ccc}.foto{width:120px;height:120px;object-fit:cover;border-radius:50%;border:4px solid #1877f2}input,textarea{width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px;box-sizing:border-box}button{background:#1877f2;color:white;border:none;padding:12px;width:100%;border-radius:8px;font-size:16px}.rep{background:#f8f9fa;padding:10px;border-radius:8px;margin-top:10px;text-align:left}</style></head><body><div class="card"><img class="foto" src="https://raw.githubusercontent.com/jaidergonzalez051999-boop/stiar-fe-y-alegria/principal/IMG-20261128-WA8176.jpg"><h2>STIAR - Fe y Alegria</h2><p>Sistema de Reportes - Jaider Gonzalez</p><form action="/guardar" method="POST"><input name="pc" placeholder="Numero de PC" required><input name="nombre" placeholder="Tu nombre" required><textarea name="problema" placeholder="Que problema tiene la PC?" required></textarea><button>Enviar Reporte</button></form>{% for r in reportes %}<div class="rep"><b>PC {{r[1]}}</b> - {{r[2]}}<br>{{r[3]}}</div>{% endfor %}</div></body></html>"""
@app.route('/')
def inicio():
    conn = sqlite3.connect('stiar.db')
    conn.execute('CREATE TABLE IF NOT EXISTS reportes (id INTEGER PRIMARY KEY, pc TEXT, nombre TEXT, problema TEXT)')
    rep = conn.execute('SELECT * FROM reportes ORDER BY id DESC').fetchall()
    conn.close()
    return render_template_string(HTML, reportes=rep)
@app.route('/guardar', methods=['POST'])
def guardar():
    conn = sqlite3.connect('stiar.db')
    conn.execute('CREATE TABLE IF NOT EXISTS reportes (id INTEGER PRIMARY KEY, pc TEXT, nombre TEXT, problema TEXT)')
    conn.execute('INSERT INTO reportes (pc,nombre,problema) VALUES (?,?,?)',(request.form['pc'],request.form['nombre'],request.form['problema']))
    conn.commit()
    conn.close()
    return redirect('/')
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
