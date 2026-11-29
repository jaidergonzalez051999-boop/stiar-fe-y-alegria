8from flask import Flask, request, render_template_string, redirect
import sqlite3
app = Flask(__name__)
def clasificar_ia(texto):
    t = texto.lower()
    if "no enciende" in t or "no prende" in t:
        return "HARDWARE - ALTA", "Revisar cable, enchufe y fuente"
    if "lento" in t or "se traba" in t or "virus" in t:
        return "SOFTWARE - MEDIA", "Limpiar virus y programas"
    if "internet" in t or "wifi" in t or "red" in t:
        return "RED - MEDIA", "Revisar cable, router y wifi"
    if "pantalla" in t or "monitor" in t:
        return "HARDWARE - ALTA", "Revisar cable VGA/HDMI"
    if "teclado" in t or "mouse" in t:
        return "HARDWARE - BAJA", "Probar con otro USB"
    if "impresora" in t:
        return "HARDWARE - MEDIA", "Revisar tinta y papel"
    return "SOFTWARE - MEDIA", "Reiniciar el equipo"
HTML = """<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><style>body{font-family:Arial;background:#f0f2f5;margin:0;padding:15px}.card{background:white;max-width:500px;margin:auto;padding:20px;border-radius:15px;text-align:center;box-shadow:0 2px 10px #ccc}.foto{width:120px;height:120px;object-fit:cover;border-radius:50%;border:4px solid #1877f2}input,textarea{width:100%;padding:10px;margin:8px 0;border:1px solid #ccc;border-radius:8px;box-sizing:border-box}button{background:#1877f2;color:white;border:none;padding:12px;width:100%;border-radius:8px;font-size:16px}.rep{background:#f8f9fa;padding:10px;border-radius:8px;margin-top:10px;text-align:left}</style></head><body><div class="card"><img class="foto" src="https://raw.githubusercontent.com/jaidergonzalez051999-boop/stiar-fe-y-alegria/main/IMG-20261128-WA8176.jpg"><h2>STIAR - Fe y Alegria</h2><p>Sistema de Reportes - Jaider Gonzalez</p><form action="/guardar" method="POST"><input name="pc" placeholder="Numero de PC" required><input name="nombre" placeholder="Tu nombre" required><textarea name="problema" placeholder="Que problema tiene la PC?" required></textarea><button>Enviar Reporte</button></form>{% for r in reportes %}<div class="rep"><b>PC {{r[1]}}</b> - {{r[2]}}<br>{{r[3]}}</div>{% endfor %}</div></body></html>"""
@app.route('/')
def inicio():
    conn = sqlite3.connect('stiar.db')
    conn.execute('CREATE TABLE IF NOT EXISTS reportes (id INTEGER PRIMARY KEY, pc TEXT, nombre TEXT, problema TEXT)')
    rep = conn.execute('SELECT * FROM reportes ORDER BY id DESC').fetchall()
    conn.close()
    return render_template_string(HTML, reportes=rep)
@app.route('/arreglado/<int:id_reporte>')
def arreglado(id_reporte):
    conexion = sqlite3.connect('stiar.db')
    conexion.execute('DELETE FROM reportes WHERE id=?', (id_reporte,))
    conexion.commit()
    conexion.close()
    return redirect('/')
@app.route('/guardar', methods=['POST'])
def guardar():
    problema = request.form['problema']
    categoria, sugerencia = clasificar_ia(problema)
    problema_con_ia = problema + " | IA: " + categoria + " - " + sugerencia
    conn = sqlite3.connect('stiar.db')
    conn.execute('CREATE TABLE IF NOT EXISTS reportes (id INTEGER PRIMARY KEY, pc TEXT, nombre TEXT, problema TEXT)')
    conn.execute('INSERT INTO reportes (pc, nombre, problema) VALUES (?, ?, ?)', (request.form['pc'], request.form['nombre'], problema_con_ia))
    conn.commit()
    conn.close()
    return redirect('/')
    
    
    
    
    

    app.run(host='0.0.0.0', port=5000)
