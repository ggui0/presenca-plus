"""Testes de fumaça para executar com o servidor local iniciado."""
import json, unittest, urllib.request, urllib.error
BASE='http://127.0.0.1:8000'

def request(path, method='GET', data=None):
    body=None if data is None else json.dumps(data).encode()
    req=urllib.request.Request(BASE+path,data=body,method=method,headers={'Content-Type':'application/json'})
    try:
        with urllib.request.urlopen(req,timeout=3) as r: return r.status,json.loads(r.read())
    except urllib.error.HTTPError as e: return e.code,json.loads(e.read())

class ApiTests(unittest.TestCase):
    def test_health(self): self.assertEqual(request('/api/health')[0],200)
    def test_students(self):
        code,data=request('/api/students'); self.assertEqual(code,200); self.assertGreaterEqual(len(data),1); self.assertIn('attendance',data[0])
    def test_intervention_persists(self):
        _,students=request('/api/students'); sid=students[0]['id']
        code,created=request('/api/interventions','POST',{'student_id':sid,'type':'Conversa de acolhimento','notes':'Teste automatizado'})
        self.assertEqual(code,201); self.assertEqual(created['student_id'],sid)
        _,items=request('/api/interventions'); self.assertTrue(any(x['id']==created['id'] for x in items))
    def test_invalid_type_rejected(self):
        _,students=request('/api/students'); code,data=request('/api/interventions','POST',{'student_id':students[0]['id'],'type':'tipo inventado','notes':''})
        self.assertEqual(code,400); self.assertIn('error',data)

if __name__=='__main__': unittest.main()
