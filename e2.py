import re
def n2t(n):
    if n < 1:
        raise ValueError("n must be ≥ 1")
    offset = 0
    length = 1
    while True:
        next_range = 94 ** length
        if n <= offset + next_range:
            break
        offset += next_range
        length += 1
    x = n - offset - 1
    chars = []
    for _ in range(length):
        x, r = divmod(x, 94)
        chars.append(chr(r + 33))
    return ''.join(reversed(chars))

def t2n(t):
    n = 0
    out = 0
    for i in t[::-1]:
        out += (ord(i) - 32) * (94 ** n)
        n += 1
    return out
def getdic(t):
	lot = re.split(r"\s+",t)
	lot = sorted(list(set(lot)))
	try:
		ind = lot.index("")
	except:
		pass
	else:
		lot = lot[:ind]+lot[ind+1:]
	ll = len(lot)
	i=1
	dic={}
	while i<=ll:
		word=lot[i-1]
		dic[word]=n2t(i)
		i+=1
	return dic
def frdic(txt,dic):
	sp = re.findall(r"\s+",txt)
	li = re.split(r'\s+',txt)
	rt = ''
	for t,s in zip(li[:-1],sp):
		savet= ''
		if t!='':
			savet=dic[t]
		rt+=savet+s
	savet=''
	if li[-1]!='':
		savet = dic[li[-1]]
	rt+= savet
	return rt
def decode(txt,lis):
	sp = re.findall(r"\s+",txt)
	li = re.split(r'\s+',txt)
	rt = ''
	for t,s in zip(li[:-1],sp):
		savet= ''
		if t!='':
			savet=lis[t2n(t)-1]
		rt+=savet+s
	savet=''
	if li[-1]!='':
		savet=lis[t2n(li[-1])-1]
	rt+= savet
	return rt