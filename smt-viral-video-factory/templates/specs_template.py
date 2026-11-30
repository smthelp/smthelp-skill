# One batch = 10 videos (V = list). Each video keeps the reference video's beat order:
# hook(3-4s, title) -> triad(2.5s, 3 pop words, no VO) -> normal x2 (problem/diversity) -> card (key fact, dimmed footage)
# -> normal x2 (method / proof, every spec paired with a measured or case figure) -> list (4-6 numbered items)
# -> normal (next step / offer) -> end (English slogan card + WhatsApp CTA; VO only).
# Every number must exist in the batch's facts ledger (facts.md). Labels/cards: (zh, en). items: one tag-preference list per visual item.
V=[]
def vid(id,slug,title,triad,slogan,shots):
    V.append(dict(id=id,slug=slug,title=title,triad=triad,slogan=slogan,
        shots=shots+[{'kind':'end','en':'Send us your board and BOM on WhatsApp.','zh':'把板子和BOM发给我们，免费评估。'}]))
vid('V000','example-slug',('中文标题','English title'),(('词1','词2','词3'),('Word1','Word2','Word3')),'Short slogan. Second beat.',[
 dict(kind='hook',en='Hook question in one line?',zh='一句话钩子？',items=[['overview']]),
 dict(kind='triad',items=[['insertion-head']]),
 dict(kind='normal',en='Problem or variety line.',zh='问题/多样性。',lab=('标签','Label'),items=[['tag-a'],['tag-b']]),
 dict(kind='normal',en='Pain point.',zh='痛点。',lab=('痛点？','Pain?'),items=[['tag-c']]),
 dict(kind='card',en='Key fact with source in facts.md.',zh='关键事实。',card=('卡片第一行\\N第二行','Card line 1\\Nline 2'),items=[['tag-d']]),
 dict(kind='normal',en='Spec, paired with a case/measured figure.',zh='额定值 + 案例实测值。',lab=('额定 X · 案例 Y','Rated X · case Y'),items=[['tag-e']]),
 dict(kind='normal',en='Method / QC proof.',zh='方法/质检证据。',lab=('证据','Proof'),items=[['tag-f']]),
 dict(kind='list',en='Item one. Item two. Item three. Item four.',zh='一、二、三、四。',
      labs=[('一','One',['tag-a']),('二','Two',['tag-b']),('三','Three',['tag-c']),('四','Four',['tag-d'])]),
 dict(kind='normal',en='Offer / next step.',zh='下一步。',lab=('免费评估','Free evaluation'),items=[['overview']]),
])
