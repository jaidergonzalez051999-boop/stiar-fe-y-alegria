from flask import Flask, render_template_string, request, redirect
import sqlite3, os
from datetime import datetime
app = Flask(__name__)
def init_db():
    conn = sqlite3.connect('stiar.db')
    conn.execute('CREATE TABLE IF NOT EXISTS reportes (id INTEGER PRIMARY KEY, fecha TEXT, nombre TEXT, area TEXT, tipo TEXT, descripcion TEXT, estado TEXT)')
    conn.commit()
    conn.close()
init_db()
HTML = """<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>S.T.I.A.R - Fe y Alegria</title><style>body{font-family:Arial;background:#f0f2f5;padding:15px}.c{max-width:600px;margin:auto;background:white;padding:20px;border-radius:12px}h1{color:#1a5c2a;text-align:center}input,select,textarea{width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px;box-sizing:border-box}button{background:#1a5c2a;color:white;padding:12px;width:100%;border:none;border-radius:8px;font-size:16px}.rep{border:1px solid #ddd;padding:10px;border-radius:8px;margin-top:10px}.ok{background:#d4edda;padding:10px;border-radius:8px;text-align:center}</style></head><body><div class="c"><h1>S.T.I.A.R</h1><p style="text-align:center">Fe y Alegria - Sistema de Reportes</p>{% if ok %}<div class="ok">Reporte guardado</div>{% endif %}<form method="POST" action="/guardar"><input name="nombre" placeholder="Tu nombre" required><select name="area" required><option value="">Elige tu area</option><option>Administracion</option><option>Docentes</option><option>Mantenimiento</option><option>Cocina</option><option>Seguridad</option><option>Otro</option></select><select name="tipo" required><option value="">Tipo de reporte</option><option>Dano / Averia</option><option>Mantenimiento</option><option>Limpieza</option><option>Sugerencia</option><option>Otro</option></select><textarea name="descripcion" placeholder="Describe el problema..." required></textarea><button type="submit">Enviar Reporte</button></form><h2>Reportes Recientes</h2>{% for r in reportes %}<div class="rep"><b>{{r[2]}}</b> - {{r[3]}} - {{r[4]}}<br>{{r[5]}}<br><small>{{r[1]}} | {{r[6]}}</small></div>{% endfor %}</div></body></html>"""
@app.route('/')
def index():
    conn = sqlite3.connect('stiar.db')
    reportes = conn.execute('SELECT * FROM reportes ORDER BY id DESC LIMIT 20').fetchall()
    conn.close()
    return render_template_string(HTML, reportes=reportes, ok=request.args.get('ok'))
@app.route('/guardar', methods=['POST'])
def guardar():
    conn = sqlite3.connect('stiar.db')
    conn.execute('INSERT INTO reportes (fecha,nombre,area,tipo,descripcion,estado) VALUES (?,?,?,?,?,?)', (datetime.now().strftime('%d/%m/%Y %H:%M'), request.form['nombre'], request.form['area'], request.form['tipo'], request.form['descripcion'], 'Pendiente'))
    conn.commit()
    conn.close()
    return redirect('/?ok=1')
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
