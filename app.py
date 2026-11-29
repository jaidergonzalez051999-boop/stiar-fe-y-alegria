from flask import Flask, request, render_template_string, redirect
import sqlite3
import os

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('reportes.db')
    conn.execute("CREATE TABLE IF NOT EXISTS reportes (id INTEGER PRIMARY KEY AUTOINCREMENT, pc TEXT, nombre TEXT, problema TEXT, categoria TEXT)")
    return conn

def clasificar_ia(texto):
    texto = texto.lower()
    if 'triste' in texto or 'deprimido' in texto or 'llorar' in texto or 'solo' in texto or 'tristeza' in texto:
        return 'Tristeza'
    if 'enojado' in texto or 'rabia' in texto or 'molesto' in texto or 'furioso' in texto or 'enojo' in texto:
        return 'Enojo'
    if 'miedo' in texto or 'ansiedad' in texto or 'nervios' in texto or 'asustado' in texto or 'ansioso' in texto:
        return 'Ansiedad / Miedo'
    if 'feliz' in texto or 'alegre' in texto or 'contento' in texto or 'bien' in texto or 'felicidad' in texto:
        return 'Felicidad'
    if 'cansado' in texto or 'estres' in texto or 'estresado' in texto or 'agotado' in texto or 'cansancio' in texto:
        return 'Estres / Cansancio'
    return 'General'

HTML = """<!DOCTYPE html><html><head><meta name='viewport' content='width=device-width, initial-scale=1'><title>La Fe y Alegria - Reportes</title><style>body{font-family:Arial;background:#f0f2f5;margin:0;padding:15px}h1{text-align:center;color:#1a73e8}form{background:white;padding:15px;border-radius:10px;box-shadow:0 2px 5px #ccc}input,textarea{width:100%;padding:12px;margin:8px 0;border:1px solid #ddd;border-radius:8px;font-size:16px}button{background:#1a73e8;color:white;border:none;padding:12px;width:100%;border-radius:8px;font-size:17px}.rep{background:white;padding:12px;margin-top:10px;border-radius:10px;box-shadow:0 1px 3px #ccc}.ia{background:#e8f0fe;color:#1a73e8;padding:5px 10px;border-radius:20px;font-size:14px;display:inline-block;margin-top:5px}.btn-borrar{background:#ff3b30 !important;color:white !important;padding:6px 12px !important;width:auto !important;font-size:14px !important;margin-top:8px;display:inline-block;text-decoration:none;border-radius:6px}</style></head><body><h1>🌟 La Fe y Alegria</h1><h3 style='text-align:center'>Sistema de Reportes</h3><form action='/guardar' method='POST'><input name='pc' placeholder='Numero de PC' required><input name='nombre' placeholder='Tu nombre' required><textarea name='problema' placeholder='¿Que problema tienes? Cuentame como te sientes...' required></textarea><button>Enviar Reporte</button></form><h3>Reportes:</h3>{% for r in reportes %}<div class='rep'><b>{{r[1]}}</b> - {{r[2]}}<br>{{r[3]}}<br><span class='ia'>🤖 IA: {{r[4]}}</span><br><a href='/borrar/{{r[0]}}' class='btn-borrar' onclick="return confirm('¿Seguro que quieres borrar este reporte?')">🗑️ Borrar</a></div>{% endfor %}</body></html>"""

@app.route('/')
def inicio():
    conn = get_db()
    reportes = conn.execute("SELECT * FROM reportes ORDER BY id DESC").fetchall()
    conn.close()
    return render_template_string(HTML, reportes=reportes)

@app.route('/guardar', methods=['POST'])
def guardar():
    pc = request.form['pc']
    nombre = request.form['nombre']
    problema = request.form['problema']
    categoria = clasificar_ia(problema)
    conn = get_db()
    conn.execute("INSERT INTO reportes (pc, nombre, problema, categoria) VALUES (?,?,?,?)", (pc, nombre, problema, categoria))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/borrar/<int:id>')
def borrar(id):
    conn = get_db()
    conn.execute("DELETE FROM reportes WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
