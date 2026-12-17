import http.server,socketserver,re,sys,os
R=sys.argv[1];port=int(sys.argv[2])
H=[l.strip().split(': ',1) for l in open(R+'/_headers').read().split('/*\n',1)[1].split('\n\n')[0].splitlines()]
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=R,**k)
    def log_message(s,*a):pass
    def end_headers(s):
        for k,v in H:
            if k!='Strict-Transport-Security' and k!='Content-Security-Policy' or True: s.send_header(k,v.replace('; upgrade-insecure-requests',''))
        super().end_headers()
socketserver.TCPServer.allow_reuse_address=True
socketserver.TCPServer(('127.0.0.1',port),Q).serve_forever()
