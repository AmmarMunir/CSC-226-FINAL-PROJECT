from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import sqlite3,json
from urllib.parse import urlparse,parse_qs
ROOT=Path(__file__).resolve().parent
DB=ROOT/'autofinder.db'
def connect():
    db=sqlite3.connect(DB); db.row_factory=sqlite3.Row; return db
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*a,**kw): super().__init__(*a,directory=str(ROOT/'static'),**kw)
    def reply(self,data,status=200):
        body=json.dumps(data).encode(); self.send_response(status); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        p=urlparse(self.path)
        if p.path!='/api/cars': return super().do_GET()
        q=parse_qs(p.query); sql='SELECT * FROM cars WHERE 1=1'; args=[]
        for key in ('make','model'):
            if q.get(key): sql+=f' AND {key} LIKE ?'; args.append('%'+q[key][0]+'%')
        for key,op in [('year','>='),('price','<='),('mileage','<=')]:
            if q.get(key):
                try: val=int(q[key][0]); assert val>=0
                except (ValueError,AssertionError): return self.reply({'error':'Invalid filter'},400)
                sql+=f' AND {key} {op} ?'; args.append(val)
        sort={'price':'price ASC','mileage':'mileage ASC','year':'year DESC'}.get(q.get('sort',[''])[0],'id ASC')
        with connect() as db: rows=db.execute(sql+' ORDER BY '+sort,args).fetchall()
        self.reply([dict(r) for r in rows])
    def do_POST(self):
        if self.path!='/api/inquiries': return self.reply({'error':'Not found'},404)
        try:
            n=int(self.headers.get('Content-Length',0)); assert 0<n<=10000
            d=json.loads(self.rfile.read(n)); car=int(d['car_id']); name=d['name'].strip(); email=d['email'].strip(); msg=d['message'].strip(); assert 0<len(name)<=100 and '@' in email and len(email)<=254 and 0<len(msg)<=2000
        except (ValueError,TypeError,KeyError,AssertionError,AttributeError): return self.reply({'error':'Invalid contact information'},400)
        with connect() as db:
            if not db.execute('SELECT 1 FROM cars WHERE id=?',(car,)).fetchone(): return self.reply({'error':'Vehicle not found'},404)
            db.execute('INSERT INTO inquiries(car_id,name,email,message) VALUES(?,?,?,?)',(car,name,email,msg))
        self.reply({'message':'Inquiry saved in demo database. No email was sent.'},201)
if __name__=='__main__':
    with connect() as db: db.executescript((ROOT/'schema.sql').read_text())
    print('Auto Finder: http://localhost:8000',flush=True); ThreadingHTTPServer(('127.0.0.1',8000),Handler).serve_forever()
