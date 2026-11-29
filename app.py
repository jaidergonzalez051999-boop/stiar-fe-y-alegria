from flask import Flask, request, render_template_string, redirect, Response, send_file, jsonify
import sqlite3, os, csv, io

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

HTML = """<!DOCTYPE html><html><head><meta name='viewport' content='width=device-width, initial-scale=1'><title>Fe y Alegria</title><link rel='manifest' href='/manifest.json'><meta name='theme-color' content='#1a73e8'><meta name='mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-capable' content='yes'><meta name='apple-mobile-web-app-title' content='Fe y Alegria'><link rel='apple-touch-icon' href='/foto'><style>body{font-family:Arial;background:#f0f2f5;margin:0;padding:15px}h1{text-align:center;color:#1a73e8;margin:5px}form{background:white;padding:15px;border-radius:10px;box-shadow:0 2px 5px #ccc}input,textarea{width:100%;padding:12px;margin:8px 0;border:1px solid #ddd;border-radius:8px;font-size:16px}button{background:#1a73e8;color:white;border:none;padding:12px;width:100%;border-radius:8px;font-size:17px}.rep{background:white;padding:12px;margin-top:10px;border-radius:10px;box-shadow:0 1px 3px #ccc}.ia{background:#e8f0fe;color:#1a73e8;padding:5px 10px;border-radius:20px;font-size:14px;display:inline-block;margin-top:5px}.btn-borrar{background:#ff3b30 !important;color:white !important;padding:6px 12px !important;width:auto !important;font-size:14px !important;margin-top:8px;display:inline-block;text-decoration:none;border-radius:6px}.btn-verde{background:#0f9d58;color:white;padding:12px;display:block;text-align:center;border-radius:8px;text-decoration:none;margin:10px 0;font-size:16px}.btn-gris{background:#666;color:white;padding:12px;display:block;text-align:center;border-radius:8px;text-decoration:none;margin:10px 0;font-size:16px}.btn-azul{background:#1a73e8;color:white;padding:12px;display:block;text-align:center;border-radius:8px;text-decoration:none;margin:10px 0;font-size:16px}.foto{width:160px;height:160px;object-fit:cover;border-radius:50%;border:4px solid #1a73e8;display:block;margin:10px auto}</style></head><body><img src='/foto' class='foto' onerror="this.style.display='none'"><h1>🌟 Fe y Alegria</h1><h3 style='text-align:center'>Sistema de Reportes - Soporte Tecnico</h3><form action='/guardar' method='POST'><input name='pc' placeholder='Numero de PC' required><input name='nombre' placeholder='Tu nombre' required><textarea name='problema' placeholder='¿Que problema tienes? Cuentame como te sientes...' required></textarea><button>Enviar Reporte</button></form><a href='/exportar' class='btn-verde'>📥 Descargar Excel / Guardar Datos</a><a href='#' onclick='window.print();return false;' class='btn-gris'>🖨️ Imprimir Pagina</a><a href='#' onclick="alert('Para instalar como app: toca los 3 puntitos arriba > Agregar a pantalla principal > Agregar');return false;" class='btn-azul'>📱 Descargar como Aplicacion</a><h3>Reportes:</h3>{% for r in reportes %}<div class='rep'><b>{{r[1]}}</b> - {{r[2]}}<br>{{r[3]}}<br><span class='ia'>🤖 IA: {{r[4]}}</span><br><a href='/borrar/{{r[0]}}' class='btn-borrar' onclick="return confirm('¿Seguro que quieres borrar este reporte?')">🗑️ Borrar</a></div>{% endfor %}</body></html>"""

@app.route('/')
def inicio():
    conn = get_db()
    reportes = conn.execute("SELECT * FROM reportes ORDER BY id DESC").fetchall()
    conn.close()
    return render_template_string(HTML, reportes=reportes)

@app.route('/manifest.json')
def manifest():
    return jsonify({"name": "Fe y Alegria", "short_name": "Fe y Alegria", "start_url": "/", "display": "standalone", "background_color": "#f0f2f5", "theme_color": "#1a73e8", "icons": [{"src": "/foto", "sizes": "512x512", "type": "image/jpeg"}]})

@app.route('/foto')
def foto():
    if os.path.exists('foto.jpg'):
        return send_file('foto.jpg', mimetype='image/jpeg')
    return '', 404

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
        mensaje = f"Nuevo reporte Fe y Alegria PC: {pc} Nombre: {nombre} Problema: {problema} - Categoria: {categoria}"
        from urllib.parse import quote
        return redirect(f"https://wa.me/584249393888?text={quote(mensaje)}")
    
    

@app.route('/borrar/<int:id>')
def borrar(id):
    conn = get_db()
    conn.execute("DELETE FROM reportes WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/exportar')
def exportar():
    conn = get_db()
    reportes = conn.execute("SELECT pc, nombre, problema, categoria FROM reportes ORDER BY id DESC").fetchall()
    conn.close()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['PC', 'Nombre', 'Problema', 'Categoria IA'])
    writer.writerows(reportes)
    return Response(output.getvalue(), mimetype='text/csv', headers={'Content-Disposition': 'attachment; filename=reportes_fe_y_alegria.csv'})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
