import re
def dictextract(s,li=[]):
	while True:
		if li == []:
			word = ''
		else:
			word = li.pop()
		pos = 0
		sp = s[pos]
		isin=False
		while True:
			try:
				sp = s[pos]
			except IndexError:
				li.append(word)
				return li
			if sp == "{" and not isin:
				isin=True
				pos+=1
				continue
			if sp=="}" and isin:
				isin=False
				pos+=1;
				continue
			if sp!="#" and isin:
				word+=s[pos]
				pos+=1
				continue
			if sp in [str(i) for i in range(10)]:
				s = s[pos:]
				ns = re.match(r'(\d+)([^\d].*)',s)
				if ns:
					num,s = ns.groups()
				else:
					num = s
				if num == '0':
					num = str(len(word)*-1)
				li.extend([word,word[:-1*int(num)]])
				if ns==None:
					return li
				break
			elif s[pos] == '#':
				word+=s[pos+1]
				pos +=1
			elif sp == '/' and s[pos+1] in [str(i) for i in range(10)]:
				pass
			else:
				word += s[pos]
			pos += 1

def normalize(s):
	dcount=0
	gt2 = False
	z2n='0123456789'
	for l in s:
		if l in z2n:
			dcount+=1
		if dcount>2:
			gt2 = True
			break
	s=s.replace("#","##")
	if gt2:
		s=s.replace("}","#}")
		s = "{"+s+"}"
	else:
		s = s.replace('/','#/')
		for n in z2n:
			s=s.replace(n,"#"+n) 
	return s
def dictshrink(li):
	if not li:
		return ''
	z2n='0123456789'
	li.reverse()
	le = len(li)
	k=li.pop()
	s = [normalize(k)]
	box=[k]
	while len(li):
		box.append(li.pop())
		com=0
		for i,j in zip(box[0],box[1]):
			if i==j:
				com+=1
			else:
				break
		dnl = str(len(box[0]) - com)
		s.append(dnl)
		
		anl = box[1][com:]
		
		if anl=='':
			s.append('/')
		s.append(normalize(anl))
		box.pop(0)
	return ''.join(s)
