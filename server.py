#!/usr/bin/env python3
"""Servidor local do Presença+: API REST simples com SQLite, usando apenas a biblioteca padrão."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import json, sqlite3, datetime, re

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / 'presenca_plus.db'
HOST, PORT = '127.0.0.1', 8000
SEED = [
 (1,'Lucas Almeida','LA','8º A',61,9,'Crítico','9 faltas nos últimos 30 dias'),
 (2,'Mariana Costa','MC','7º B',68,7,'Crítico','Frequência abaixo do esperado'),
 (3,'Pedro Henrique','PH','9º A',72,6,'Crítico','Queda de frequência recente'),
 (4,'Ana Clara Santos','AS','8º B',78,5,'Atenção','5 faltas nos últimos 30 dias'),
 (5,'Gabriel Souza','GS','6º A',84,4,'Atenção','Monitorar frequência semanal'),
 (6,'Beatriz Lima','BL','7º A',96,1,'Regular','Frequência regular'),
]

def connect():
    con=sqlite3.connect(DB_PATH); con.row_factory=sqlite3.Row; con.execute('PRAGMA foreign_keys=ON'); return con

def init_db():
    with connect() as db:
        db.execute('''CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY, name TEXT NOT NULL, initials TEXT NOT NULL, class TEXT NOT NULL, attendance INTEGER NOT NULL CHECK(attendance BETWEEN 0 AND 100), absences INTEGER NOT NULL CHECK(absences>=0), status TEXT NOT NULL CHECK(status IN ('Crítico','Atenção','Regular')), reason TEXT NOT NULL)''')
        db.execute('''CREATE TABLE IF NOT EXISTS interventions(id INTEGER PRIMARY KEY AUTOINCREMENT, student_id INTEGER NOT NULL REFERENCES students(id), type TEXT NOT NULL, notes TEXT NOT NULL DEFAULT '', created_at TEXT NOT NULL)''')
        count=db.execute('SELECT COUNT(*) n FROM students').fetchone()['n']
        if count==0: db.executemany('INSERT INTO students VALUES(?,?,?,?,?,?,?,?)',SEED)

def student_dict(row): return dict(row)
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs): super().__init__(*args,directory=str(ROOT),**kwargs)
    def log_message(self,fmt,*args): print('[HTTP]',fmt%args)
    def send_json(self,code,data):
        body=json.dumps(data,ensure_ascii=False).encode(); self.send_response(code); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Content-Length',str(len(body))); self.send_header('Cache-Control','no-store'); self.end_headers(); self.wfile.write(body)
    def body_json(self):
        try:
            n=int(self.headers.get('Content-Length','0'))
            if n>20000: raise ValueError('Corpo da requisição muito grande.')
            data=json.loads(self.rfile.read(n) or b'{}')
            if not isinstance(data,dict): raise ValueError('O corpo deve ser um objeto JSON.')
            return data
        except (ValueError, json.JSONDecodeError) as e: raise ValueError('JSON inválido ou requisição muito grande.') from e
    def do_GET(self):
        if self.path=='/api/health': return self.send_json(200,{'status':'ok','database':'sqlite','demo_data':True})
        if self.path=='/api/students':
            with connect() as db: return self.send_json(200,[student_dict(r) for r in db.execute('SELECT * FROM students ORDER BY id')])
        if self.path=='/api/interventions':
            with connect() as db:
                rows=db.execute('''SELECT i.id,i.student_id,s.name AS student,i.type,i.notes,i.created_at FROM interventions i JOIN students s ON s.id=i.student_id ORDER BY i.id DESC''').fetchall()
                return self.send_json(200,[dict(r) for r in rows])
        if self.path.startswith('/api/'): return self.send_json(404,{'error':'Endpoint não encontrado.'})
        return super().do_GET()
    def do_POST(self):
        try: data=self.body_json()
        except ValueError as e: return self.send_json(400,{'error':str(e)})
        if self.path=='/api/interventions':
            sid=data.get('student_id'); kind=data.get('type'); notes=data.get('notes','')
            allowed={'Conversa de acolhimento','Contato com responsável','Encaminhamento à equipe pedagógica','Plano de acompanhamento'}
            if not isinstance(sid,int): return self.send_json(400,{'error':'Selecione um aluno válido.'})
            if kind not in allowed: return self.send_json(400,{'error':'Tipo de intervenção inválido.'})
            if not isinstance(notes,str) or len(notes)>1000: return self.send_json(400,{'error':'As observações devem ter até 1000 caracteres.'})
            with connect() as db:
                if not db.execute('SELECT id FROM students WHERE id=?',(sid,)).fetchone(): return self.send_json(404,{'error':'Aluno não encontrado.'})
                cur=db.execute('INSERT INTO interventions(student_id,type,notes,created_at) VALUES(?,?,?,?)',(sid,kind,notes.strip(),datetime.datetime.now().astimezone().isoformat(timespec='seconds')))
                row=db.execute('SELECT i.id,i.student_id,s.name AS student,i.type,i.notes,i.created_at FROM interventions i JOIN students s ON s.id=i.student_id WHERE i.id=?',(cur.lastrowid,)).fetchone()
                return self.send_json(201,dict(row))
        m=re.fullmatch(r'/api/students/(\d+)/follow-up',self.path)
        if m:
            sid=int(m.group(1))
            with connect() as db:
                cur=db.execute("UPDATE students SET status='Atenção', reason='Intervenção registrada — acompanhar evolução' WHERE id=? AND status='Crítico'",(sid,))
                if cur.rowcount==0:
                    if not db.execute('SELECT id FROM students WHERE id=?',(sid,)).fetchone(): return self.send_json(404,{'error':'Aluno não encontrado.'})
                return self.send_json(200,{'ok':True,'message':'Caso atualizado para acompanhamento.'})
        return self.send_json(404,{'error':'Endpoint não encontrado.'})

def main():
    init_db(); server=ThreadingHTTPServer((HOST,PORT),Handler)
    print(f'Presença+ disponível em http://{HOST}:{PORT}')
    print(f'Banco SQLite: {DB_PATH}')
    try: server.serve_forever()
    except KeyboardInterrupt: print('\nServidor encerrado.')
    finally: server.server_close()
if __name__=='__main__': main()
