from io import StringIO

f=StringIO()
f.write('hello')
f.write(' ')
f.write('world')

print(f.getvalue()) #getvalue用于获得写入后的str

from io import BytesIO

f=BytesIO()
f.write('中文'.encode('utf-8'))
print(f.getvalue())
