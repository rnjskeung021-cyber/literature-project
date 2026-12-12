"""문학 속 또 다른 나 — 고전문학. 실행: streamlit run app.py"""
from html import escape
import streamlit as st


def character(name, title, values, color, symbol, story, match, reflect, recommend):
    return dict(name=name, title=title, values=values, color=color, symbol=symbol,
                story=story, match=match, reflect=reflect, recommend=recommend)


def question(title, scene, prompt, options, mapping, palette):
    return dict(title=title, scene=scene, prompt=prompt, options=list(zip(options, mapping)), palette=palette)

# ── 1. 작품, 결과 인물, 질문 데이터: 내용과 색상은 여기서 수정 ──
BOOKS = {
    'prince': {
        'name':'어린 왕자', 'author':'앙투안 드 생텍쥐페리', 'english':'THE LITTLE PRINCE',
        'theme':'눈에 보이는 것 너머에서 나는 무엇을 소중하게 여길까?',
        'intro':'사막에 불시착한 비행사는 작은 별에서 온 어린 왕자를 만난다. 어린 왕자는 여러 별을 여행하며 어른들의 가치관에 의문을 품고, 지구에서 여우를 만나 관계와 책임의 의미를 다시 생각한다.',
        'palette':('#243B60','#0C172A','#E8BE60','star'),
        'characters':{
            'prince':character('어린 왕자','세상의 본질을 탐색하는 여행자','호기심, 진정성, 성찰','#E8BE60','✦',
                '여러 별을 여행하며 어른들이 중시하는 가치에 의문을 품는다. 장미와의 갈등으로 떠났지만, 여우와의 만남을 통해 자신이 떠나온 관계의 의미를 새롭게 이해한다.',
                '익숙한 기준에 질문을 던지고 경험을 통해 자신에게 중요한 것을 다시 찾아가는 선택에 공감했다.',
                '내가 당연하다고 믿었던 기준 중 다시 생각해 보고 싶은 것은 무엇일까?',
                '『어린 왕자』에서 여러 별의 어른들과 장미를 바라보는 어린 왕자의 시선이 어떻게 달라지는지 읽어 보자. 『오만과 편견』의 엘리자베스가 판단을 수정하는 과정과 비교해 보는 것도 좋다.'),
            'fox':character('여우','관계의 의미를 아는 사람','신뢰, 관계, 책임','#D89060','◆',
                '어린 왕자에게 관계가 만들어지는 데 시간과 정성이 필요함을 알려 준다. 만남으로 생긴 특별함에는 헤어짐의 아쉬움과 서로에 대한 책임도 따른다는 점을 보여 준다.',
                '함께 보낸 시간, 신뢰를 쌓는 과정, 관계를 지속하는 책임에 의미를 두었다.',
                '내가 소중하게 여기는 관계를 위해 지금 실천할 수 있는 작은 행동은 무엇일까?',
                '『어린 왕자』에서 여우와 어린 왕자가 가까워지는 과정과 헤어짐의 의미를 다시 읽어 보자. 『빨간 머리 앤』의 앤과 다이애나가 우정을 쌓아 가는 모습과 함께 생각해 보아도 좋다.'),
            'rose':character('장미','자신의 마음을 소중히 여기는 사람','애정, 자존감, 솔직함','#D77D91','✿',
                '어린 왕자를 아끼면서도 자존심 때문에 애정을 솔직하게 전하지 못한다. 이별을 앞두고 자신의 마음을 드러내며 관계에서 표현과 이해가 얼마나 중요한지 보여 준다.',
                '자신의 감정과 소중한 바람을 알아차리고 마음을 표현하는 문제에 주목했다.',
                '자존심 때문에 전하지 못한 마음이 있다면 어떤 방식으로 표현할 수 있을까?',
                '『어린 왕자』에서 장미의 말과 행동이 엇갈리는 장면을 다시 읽어 보자. 『오만과 편견』에서 다아시의 표현 방식과 실제 행동이 어떻게 다른지도 비교할 수 있다.'),
            'pilot':character('비행사','다른 시선을 이해하는 관찰자','이해, 공감, 상상력','#8DAFD6','☾',
                '어린 시절 자신의 그림을 이해받지 못한 경험이 있다. 사막에서 어린 왕자의 이야기를 들으며 익숙한 어른들의 관점에서 벗어나 삶을 바라보는 다른 시선을 발견한다.',
                '타인의 말 뒤에 있는 관점을 살피고 익숙한 세상을 새로운 시각으로 이해하려는 선택에 공감했다.',
                '나와 다르게 생각하는 사람의 관점을 이해하려면 어떤 질문을 해 볼 수 있을까?',
                '『어린 왕자』의 첫 그림과 비행사가 어린 왕자를 만나는 장면을 함께 읽어 보자. 『빨간 머리 앤』에서 매슈가 앤의 이야기를 받아들이는 방식과 비교해 보아도 좋다.'),
        },
        'questions':[
            question('별들의 여행','어린 왕자는 여러 별을 여행하며 권력, 칭찬, 소유를 중요하게 생각하는 어른들을 만난다.','주변 사람들이 모두 중요하다고 여기는 목표가 나에게는 의미 있게 느껴지지 않는다면?',[
                '그 목표가 정말 중요한지 스스로 질문하고 다른 가능성을 찾아본다.','그 목표가 내가 소중히 여기는 관계에 어떤 영향을 주는지 생각한다.','내가 진정으로 원하고 소중하게 느끼는 것을 먼저 확인한다.','사람들이 왜 그 목표를 중요하게 여기는지 각자의 관점에서 살펴본다.'],['prince','fox','rose','pilot'],('#172D50','#0B1428','#F4D17E','star')),
            question('장미의 마음','장미는 어린 왕자를 아끼면서도 자존심 때문에 마음과 다른 말을 하곤 한다.','소중한 친구가 자신의 마음을 잘 표현하지 못해 오해가 생긴다면?',[
                '시간을 들여 대화하고 서로의 신뢰를 다시 쌓는다.','내가 느낀 서운함과 소중한 마음을 솔직하게 표현한다.','친구의 말 뒤에 어떤 마음과 사정이 있었는지 생각한다.','무엇이 오해를 만들었는지 돌아보고 관계의 의미를 다시 생각한다.'],['fox','rose','pilot','prince'],('#503047','#25192C','#F2A9BC','rose')),
            question('비행사의 그림','비행사는 어릴 때 그린 그림을 어른들이 제대로 이해하지 못하자 그림 그리기를 포기했던 경험이 있다.','내가 만든 작품이나 생각을 사람들이 잘 이해하지 못한다면?',[
                '다른 사람의 평가와 별개로 나에게 의미 있는 표현을 지킨다.','서로 다른 시각에서 어떻게 보이는지 이야기해 본다.','익숙한 표현에 얽매이지 않고 새로운 방법을 탐색한다.','가까운 사람과 시간을 보내며 서로의 생각을 알아 간다.'],['rose','pilot','prince','fox'],('#26475E','#15253C','#AAD8F1','plane')),
            question('장미가 가득한 정원','어린 왕자는 지구에서 수많은 장미를 보고 자신의 장미가 유일하지 않다는 사실에 당황한다.','내가 특별하다고 생각했던 것이 다른 사람에게는 평범한 것임을 알게 된다면?',[
                '나와 다른 사람이 특별함을 느끼는 기준이 어떻게 다른지 생각한다.','그 경험을 통해 내가 생각했던 특별함의 의미를 다시 찾아본다.','그것과 함께 보낸 시간과 내가 기울인 정성을 떠올린다.','남들이 어떻게 보든 그것이 내게 어떤 감정을 주는지 살핀다.'],['pilot','prince','fox','rose'],('#304D40','#162C2A','#E5C29D','garden')),
            question('여우와의 만남','여우는 어린 왕자와 조금씩 가까워지며 관계가 만들어지는 과정을 알려 준다.','여우와 어린 왕자의 만남에서 가장 의미 있다고 생각하는 것은?',[
                '새로운 만남을 통해 이전에는 몰랐던 가치를 발견한 점','서로에게 특별한 존재가 되기까지 시간과 책임이 필요하다는 점','누군가를 특별히 여기며 자신의 애정을 알아차리게 된 점','서로 다른 존재가 상대의 관점을 알아 가는 점'],['prince','fox','rose','pilot'],('#60402B','#30241E','#F2BA78','fox')),
            question('다시 생각하는 장미','어린 왕자는 장미와 갈등을 겪고 떠나지만, 여행을 통해 장미가 자신에게 어떤 존재인지 돌아본다.','어린 왕자와 장미의 관계를 통해 가장 중요하게 바라보게 된 것은?',[
                '마음을 나누는 관계에는 지속적인 관심과 책임이 필요하다는 점','애정이 있더라도 마음을 제대로 표현하지 않으면 오해가 생긴다는 점','상대방이 표현하는 방식과 그 안에 담긴 마음을 구분해야 한다는 점','새로운 경험을 통해 이전의 판단을 바꿀 수 있다는 점'],['fox','rose','pilot','prince'],('#4C3047','#231A30','#F0A1B3','rose')),
            question('별을 바라보는 시선','비행사는 어린 왕자와의 만남을 통해 어른들의 기준으로는 설명하기 어려운 것들을 다시 바라본다.','이 작품이 삶의 중요한 가치를 전달하는 방식에서 가장 인상 깊은 것은?',[
                '자신이 진정으로 소중하게 느끼는 마음을 되돌아보게 하는 점','상상력과 다른 존재의 시선을 통해 익숙한 세상을 새롭게 보는 점','당연해 보이는 삶의 기준에 질문을 던지게 하는 점','소중한 관계가 일상의 관심과 책임에서 비롯됨을 보여 주는 점'],['rose','pilot','prince','fox'],('#333961','#16182E','#C9C9FF','moon')),
        ],
    },
    'anne':{
        'name':'빨간 머리 앤','author':'루시 모드 몽고메리','english':'ANNE OF GREEN GABLES',
        'theme':'평범한 일상을 특별하게 만들어 주는 나만의 방식은 무엇일까?',
        'intro':'초록 지붕 집에 오게 된 앤 셜리는 낯선 환경과 여러 실수 속에서도 상상력을 잃지 않는다. 마릴라와 매슈의 서로 다른 돌봄, 다이애나와의 우정을 통해 자신과 공동체의 의미를 알아 간다.',
        'palette':('#355142','#162B24','#E8CDA2','house'),
        'characters':{
            'anne':character('앤 셜리','평범한 세상을 특별하게 만드는 몽상가','상상력, 열정, 성장','#D98959','✧',
                '낯선 환경에서도 자연과 일상에 자신만의 의미를 부여한다. 상상력과 열정은 새로운 가능성을 열지만 때로 실수와 갈등으로 이어지기도 한다. 앤은 경험을 통해 자신의 꿈과 책임을 함께 배워 간다.',
                '새로운 가능성을 상상하고 실수 속에서도 배움과 즐거움을 발견하는 태도에 공감했다.',
                '나의 상상력이나 열정이 일상을 바꾸었던 경험은 무엇이며, 그 과정에서 어떤 책임을 배웠을까?',
                '『빨간 머리 앤』에서 앤이 평범한 장소를 특별하게 바라보는 장면과 실수 이후의 변화를 함께 읽어 보자. 『어린 왕자』의 익숙한 세계를 새롭게 보는 시선과 비교해도 좋다.'),
            'marilla':character('마릴라 커스버트','삶의 중심을 잡아 주는 현실주의자','책임, 원칙, 실용성','#5F806B','▣',
                '앤을 돌보며 규칙과 책임을 가르친다. 엄격한 태도 때문에 앤과 갈등을 겪기도 하지만 함께 생활하면서 자신의 방식과 애정을 돌아보게 된다.',
                '실수의 원인을 파악하고 구체적인 해결책을 찾거나 자신의 행동에 책임지는 관점에 공감했다.',
                '내가 지키는 원칙이 상대의 성장을 돕는지, 때로는 바꿀 필요가 있는지 어떻게 판단할까?',
                '『빨간 머리 앤』에서 마릴라의 가르침과 애정이 어떻게 함께 드러나는지 살펴보자. 『오만과 편견』의 샬럿이 현실적 조건을 고려하는 방식과 비교해 볼 수 있다.'),
            'matthew':character('매슈 커스버트','말없이 마음을 전하는 사람','수용, 배려, 이해','#B5A184','❧',
                '앤의 이야기를 들어 주고 그녀의 독특한 모습을 받아들인다. 조용한 성격 때문에 자신의 뜻을 앞세우지 않지만 앤에게 필요한 관심과 지지를 행동으로 보여 준다.',
                '다른 사람을 있는 그대로 이해하고 필요한 때에 조용히 지지하는 선택에 의미를 두었다.',
                '상대를 배려하면서도 내가 필요한 말이나 의견을 전할 방법은 무엇일까?',
                '『빨간 머리 앤』에서 매슈가 앤을 대하는 작은 행동을 눈여겨보자. 『어린 왕자』의 비행사가 다른 시선을 받아들이는 과정과 함께 읽어 보아도 좋다.'),
            'diana':character('다이애나 배리','추억을 함께 만들어 가는 동반자','우정, 친밀감, 소속감','#D79AAF','❀',
                '앤과 일상의 이야기를 나누며 깊은 우정을 쌓는다. 두 사람의 관계는 즐거운 추억뿐 아니라 뜻밖의 실수와 오해도 겪으며 우정을 이어 가는 일이 무엇인지 보여 준다.',
                '함께 시간을 보내고 마음을 나누며 소속감과 우정을 쌓는 선택에 공감했다.',
                '친구와 생각이 다르거나 오해가 생겼을 때 우정을 지키면서 내 의견을 표현하려면 어떻게 할까?',
                '『빨간 머리 앤』에서 앤과 다이애나의 우정이 즐거운 순간과 어려움을 어떻게 지나가는지 읽어 보자. 『어린 왕자』의 여우가 관계에 부여하는 의미와 비교해 보아도 좋다.'),
        },
        'questions':[
            question('초록 지붕 집','앤은 낯선 환경에 들어서면서 자신만의 상상력으로 새로운 일상을 만들어 간다.','새로운 학교나 모임에 처음 들어간다면?',[
                '앞으로 어떤 재미있는 일이 생길지 상상한다.','새로운 환경의 규칙과 분위기부터 파악한다.','주변을 살피며 자연스럽게 적응한다.','함께 시간을 보낼 수 있는 친구를 찾는다.'],['anne','marilla','matthew','diana'],('#3C5D48','#172C24','#DCE8AB','house')),
            question('뜻밖의 실수','앤은 의도하지 않은 실수를 저지르며 여러 사람과 갈등을 겪기도 한다.','내 실수로 주변 사람에게 불편을 주었다면?',[
                '문제의 원인을 파악하고 다시 발생하지 않도록 한다.','상대가 어떤 마음이었을지 생각하고 필요한 도움을 준다.','솔직하게 사과하고 다시 편하게 지낼 방법을 찾는다.','속상하더라도 이번 경험에서 배울 점을 찾는다.'],['marilla','matthew','diana','anne'],('#694B35','#35281F','#F1C58F','book')),
            question('조용한 응원','매슈는 앤의 이야기를 들어 주고, 그녀를 있는 그대로 받아들인다.','친구가 새로운 도전을 앞두고 자신 없어 한다면?',[
                '친구의 가능성을 믿고 이야기를 들어 준다.','함께 준비하며 혼자가 아니라는 느낌을 준다.','도전에 성공했을 때의 즐거운 모습을 함께 상상한다.','구체적으로 무엇을 준비하면 좋을지 알려 준다.'],['matthew','diana','anne','marilla'],('#44594A','#25332B','#D8D5A8','leaf')),
            question('잊지 못할 하루','앤과 다이애나는 함께 보내는 시간 속에서 특별한 우정을 만들어 간다.','친구와 하루를 보낸다면 가장 기억에 남을 것 같은 순간은?',[
                '서로만 아는 이야기를 나누며 웃었던 순간','새로운 장소를 발견하고 즐거운 경험을 했던 순간','함께 준비한 일을 성공적으로 마무리했던 순간','특별한 말을 하지 않아도 편안했던 순간'],['diana','anne','marilla','matthew'],('#654459','#392738','#F4C0D4','garden')),
            question('상상하는 힘','앤은 평범한 자연과 장소에도 특별한 의미를 부여한다.','앤의 상상력이 가진 가장 큰 가치는 무엇이라고 생각하는가?',[
                '평범한 일상에서도 새로운 즐거움을 발견하게 한다는 것','현실에서 새로운 목표를 찾을 수 있게 한다는 것','다른 사람만의 독특한 세계를 이해하게 한다는 것','소중한 사람들과 특별한 추억을 만들 수 있다는 것'],['anne','marilla','matthew','diana'],('#486458','#253C38','#E9CF9C','sun')),
            question('서로 다른 애정 표현','마릴라와 매슈는 서로 다른 방식으로 앤을 아끼고 돌본다.','두 사람의 모습에서 가장 의미 있다고 생각하는 것은?',[
                '상대의 성장을 위해 필요한 가르침을 주는 것','상대를 있는 그대로 받아들이고 믿어 주는 것','자신을 아끼는 사람들과 깊은 유대감을 형성하는 것','새로운 관계를 통해 서로의 삶이 변화하는 것'],['marilla','matthew','diana','anne'],('#64543E','#352E25','#F1D2A2','house')),
            question('성장한다는 것','앤은 다양한 경험을 통해 점차 성장하며 자신이 속한 공동체를 소중히 여긴다.','성장하는 과정에서 가장 중요하다고 생각하는 것은?',[
                '자신을 믿어 주는 존재를 만나는 것','다양한 사람들과 관계를 쌓고 추억을 나누는 것','실패와 실수 속에서도 꿈을 잃지 않는 것','자신의 선택과 행동에 책임지는 법을 배우는 것'],['matthew','diana','anne','marilla'],('#385B49','#1A352B','#DDE7AA','leaf')),
        ],
    },
    'pride':{
        'name':'오만과 편견','author':'제인 오스틴','english':'PRIDE AND PREJUDICE',
        'theme':'나는 어떤 기준으로 사람을 판단하고 관계를 선택할까?',
        'intro':'엘리자베스와 다아시는 서로에 대한 첫인상과 자존심으로 오해를 겪는다. 제인의 선의와 샬럿의 현실적인 선택도 함께 그려지며, 사람을 판단하는 기준과 자신의 삶을 선택하는 태도를 돌아보게 한다.',
        'palette':('#3E4B60','#202834','#DCC5A5','letter'),
        'characters':{
            'elizabeth':character('엘리자베스 베넷','스스로 판단하는 독립적인 사색가','주체성, 통찰, 성찰','#82936B','✦',
                '주변의 평가에 쉽게 휩쓸리지 않고 자신의 기준으로 사람과 삶을 판단한다. 그러나 첫인상에 기대어 다아시를 오해하기도 하며, 새로운 사실을 접한 뒤 자신의 판단을 수정한다.',
                '스스로 납득할 수 있는 판단을 중요하게 여기고 자신의 생각을 다시 살피는 선택에 공감했다.',
                '내가 스스로 내린 판단도 편견이 될 수 있다는 사실을 어떤 방식으로 확인할 수 있을까?',
                '『오만과 편견』에서 엘리자베스의 첫인상과 이후 판단이 달라지는 과정을 읽어 보자. 『어린 왕자』에서 익숙한 가치 기준에 의문을 던지는 장면과 비교해 볼 수 있다.'),
            'darcy':character('피츠윌리엄 다아시','신중하게 마음을 드러내는 사람','신념, 책임, 자존심','#465876','◇',
                '자신의 기준과 자존심 때문에 엘리자베스와 오해를 겪는다. 상대의 지적을 접하고 자신의 태도를 돌아보며 이후 행동으로 달라진 모습을 보여 준다.',
                '신중한 판단, 자신의 선택에 대한 책임, 꾸준한 행동으로 진심을 드러내는 태도에 공감했다.',
                '내 신념을 지키는 일과 다른 사람의 지적을 받아들이는 일 사이에서 균형을 어떻게 잡을까?',
                '『오만과 편견』에서 다아시의 말과 이후 행동이 어떻게 달라지는지 살펴보자. 『어린 왕자』의 장미가 자존심과 애정 사이에서 겪는 갈등과 비교해 보아도 좋다.'),
            'jane':character('제인 베넷','타인의 좋은 면을 발견하는 사람','선의, 신뢰, 관용','#CDA7AC','❀',
                '다른 사람을 쉽게 나쁘게 판단하지 않고 좋은 면을 보려고 한다. 하지만 선의를 지키는 태도만으로는 상대의 의도나 상황을 충분히 파악하기 어려울 때도 있음을 보여 준다.',
                '타인의 사정을 고려하고 상대에게 다시 이해할 기회를 주는 태도에 의미를 두었다.',
                '타인의 좋은 면을 믿는 동시에 사실과 행동을 확인하려면 어떤 태도가 필요할까?',
                '『오만과 편견』에서 제인과 엘리자베스가 같은 사람을 바라보는 관점의 차이를 읽어 보자. 『빨간 머리 앤』의 매슈가 앤을 이해하는 방식과 비교할 수 있다.'),
            'charlotte':character('샬럿 루커스','현실 속에서 답을 찾는 사람','실용성, 안정, 현실 판단','#AD967A','▤',
                '자신의 생활 조건과 미래의 안정을 고려해 엘리자베스와 다른 선택을 한다. 당시 사회의 제약 속에서 현실적인 판단을 내리는 모습은 이상과 생활 조건 사이의 긴장을 보여 준다.',
                '감정이나 기대만이 아니라 구체적인 조건과 실현 가능한 대안을 고려하는 선택에 공감했다.',
                '현실적인 선택을 해야 할 때 포기할 수 없는 나의 가치와 조정할 수 있는 조건은 무엇일까?',
                '『오만과 편견』에서 샬럿과 엘리자베스가 서로 다른 삶의 조건과 기준으로 결정을 내리는 장면을 비교해 보자. 『빨간 머리 앤』의 마릴라가 현실과 애정을 함께 고려하는 방식도 살펴볼 만하다.'),
        },
        'questions':[
            question('첫인상의 함정','엘리자베스와 다아시는 서로에 대한 첫인상으로 인해 상대를 오해하게 된다.','처음 만난 사람이 나에게 좋지 않은 인상을 남겼다면?',[
                '어떤 행동이 그런 인상을 주었는지 스스로 판단한다.','충분히 알게 되기 전까지는 일정한 거리를 유지한다.','내가 알지 못하는 사정이 있을 것이라고 생각한다.','앞으로 그 사람과 어떤 관계를 맺어야 할지 고려한다.'],['elizabeth','darcy','jane','charlotte'],('#445368','#222C3B','#D9C5AA','letter')),
            question('사람들의 평가','작품 속 인물들은 사회적 지위와 재산, 주변의 평판을 통해 다른 사람을 판단하곤 한다.','주변에서 좋다고 평가하는 사람이 나와 잘 맞지 않는다면?',[
                '주변의 평가와 관계없이 내가 중요하게 여기는 기준을 지킨다.','그 사람의 다른 장점도 알아보려 노력한다.','실제로 어떤 관계를 맺는 것이 합리적인지 판단한다.','다른 사람의 의견보다 내가 직접 경험한 것을 중요하게 여긴다.'],['darcy','jane','charlotte','elizabeth'],('#575047','#302B28','#DCC4A0','house')),
            question('마음을 표현하는 방법','다아시는 자신의 마음을 표현하는 데 서툴지만 행동을 통해 달라진 모습을 보여 준다.','소중한 사람에게 마음을 전하고 싶다면?',[
                '따뜻한 말로 내가 느끼는 마음을 표현한다.','상대에게 실질적으로 필요한 도움을 준다.','서로 솔직하게 생각을 나눌 수 있는 대화를 한다.','말보다는 꾸준한 행동으로 진심을 보여 준다.'],['jane','charlotte','elizabeth','darcy'],('#66505D','#332B38','#F1CCD1','letter')),
            question('중요한 결정','샬럿은 이상적인 기대보다는 자신의 생활 조건과 미래를 고려해 결정을 내린다.','내가 원하던 선택이 현실적으로 어려운 상황이라면?',[
                '주어진 조건 안에서 가장 합리적인 대안을 찾는다.','내가 중요하게 여기는 가치를 포기하지 않는 방법을 찾는다.','충분히 고민한 후 결정하고 그 선택에 책임진다.','주변 사람들과의 관계와 행복도 함께 고려한다.'],['charlotte','elizabeth','darcy','jane'],('#60533F','#352E25','#E5CD9F','book')),
            question('판단이 바뀌는 순간','엘리자베스는 다아시에 대해 자신이 내렸던 판단이 잘못되었을 수 있음을 깨닫는다.','이 과정에서 가장 의미 있다고 생각하는 것은?',[
                '자신의 판단이 틀렸음을 인정하고 생각을 수정하는 태도','상대에게 말과 행동으로 자신의 진심을 증명하는 태도','사람의 좋은 면을 발견하고 다시 바라볼 수 있는 태도','감정과 첫인상뿐 아니라 구체적인 사실을 고려하는 태도'],['elizabeth','darcy','jane','charlotte'],('#465B4A','#24352D','#D6E1B8','book')),
            question('서로 다른 삶의 선택','엘리자베스와 샬럿은 중요한 삶의 선택에서 서로 다른 기준을 보여 준다.','두 사람의 차이를 통해 가장 중요하게 생각하게 된 것은?',[
                '자신의 가치관과 선택에 책임을 지는 것','다른 사람이 내린 선택도 존중할 수 있는 것','자신의 생활 환경과 미래를 현실적으로 고려하는 것','주변의 기대보다 스스로 납득할 수 있는 선택을 하는 것'],['darcy','jane','charlotte','elizabeth'],('#575469','#302B3A','#E3CDE6','leaf')),
            question('오만과 편견을 넘어서','','사람을 제대로 이해하기 위해 가장 필요한 태도는 무엇이라고 생각하는가?',[
                '처음부터 상대의 단점만을 보지 않는 열린 마음','감정뿐 아니라 실제 상황과 행동을 살펴보는 판단력','자신의 생각과 판단을 끊임없이 돌아보는 태도','자신이 지닌 자존심을 돌아보고 행동으로 신뢰를 쌓는 자세'],['jane','charlotte','elizabeth','darcy'],('#3D5063','#202B3A','#D9C7A9','sun')),
        ],
    },
}

# ── 2. 점수 계산: 선택지에 대응하는 인물 1점, 공동 1위는 모두 반환 ──
def score_answers(book_id, answers):
    book = BOOKS[book_id]
    if len(answers) != 7 or any(type(a) is not int or a not in range(4) for a in answers):
        raise ValueError('7개 질문에 모두 응답해야 합니다.')
    scores = dict.fromkeys(book['characters'], 0)
    for q, a in zip(book['questions'], answers):
        scores[q['options'][a][1]] += 1
    winners = [key for key, score in scores.items() if score == max(scores.values())]
    return scores, winners

# ── 3. 디자인: 직접 그린 기하학적 장면 SVG (외부 이미지 불필요) ──
ART = {
    'star': '<circle cx="160" cy="66" r="39" fill="currentColor" opacity=".08"/><path d="M160 17 171 49 205 49 178 69 188 101 160 82 132 101 142 69 115 49 149 49Z" fill="currentColor" opacity=".95"/><ellipse cx="160" cy="66" rx="75" ry="23" transform="rotate(-22 160 66)" fill="none" stroke="currentColor" opacity=".35"/>',
    'moon': '<path d="M182 16a46 46 0 1 0 18 82A48 48 0 0 1 182 16Z" fill="currentColor" opacity=".9"/><path d="M220 26v22m-11-11h22M99 23v14m-7-7h14" stroke="currentColor" stroke-width="2"/>',
    'rose': '<path d="M160 67Q152 92 165 119M160 93Q125 70 122 91Q138 106 160 93M160 103Q193 78 201 92Q185 112 160 103" fill="none" stroke="#9CB991" stroke-width="3"/><g fill="currentColor"><ellipse cx="145" cy="46" rx="23" ry="17" transform="rotate(-32 145 46)"/><ellipse cx="176" cy="46" rx="23" ry="17" transform="rotate(32 176 46)"/><ellipse cx="160" cy="31" rx="19" ry="24"/><ellipse cx="160" cy="59" rx="25" ry="14" opacity=".85"/></g><circle cx="160" cy="45" r="9" fill="#fff" opacity=".3"/>',
    'fox': '<path d="M104 74 101 20 143 52Q160 44 177 52L219 20 216 74 160 118Z" fill="currentColor"/><path d="M111 34 137 55 113 62M209 34 183 55 207 62" fill="#352820" opacity=".6"/><path d="M104 74Q136 70 160 118Q184 70 216 74L160 118Z" fill="#F8E5C8"/><g fill="#302922"><circle cx="137" cy="73" r="3.5"/><circle cx="183" cy="73" r="3.5"/><ellipse cx="160" cy="105" rx="6" ry="4"/></g>',
    'plane': '<path d="M63 77 252 22 187 111 156 75 125 98 131 68Z" fill="currentColor" opacity=".88"/><path d="M131 68 252 22 156 75 125 98Z" fill="#fff" opacity=".25"/><path d="M54 104Q84 83 115 103" fill="none" stroke="currentColor" stroke-dasharray="3 7" stroke-width="2"/>',
    'house': '<path d="M105 58 160 16 215 58Z" fill="currentColor"/><rect x="115" y="58" width="90" height="58" rx="2" fill="#EEE3C9"/><rect x="151" y="80" width="18" height="36" fill="#597B63"/><g fill="#597B63"><rect x="125" y="71" width="16" height="19"/><rect x="179" y="71" width="16" height="19"/></g><path d="M75 116V52m0 0-19 30h38Zm170 64V52m0 0-19 30h38Z" stroke="#92B99A" fill="#92B99A" stroke-width="2"/>',
    'leaf': '<path d="M160 117Q147 77 160 21" fill="none" stroke="currentColor" stroke-width="3"/><path d="M156 78Q91 77 107 30Q153 31 156 78M157 94Q217 94 224 47Q175 39 157 94M160 48Q142 16 176 8Q197 33 160 48" fill="currentColor" opacity=".8"/>',
    'letter': '<rect x="85" y="27" width="150" height="91" rx="6" fill="currentColor" opacity=".9"/><path d="M87 32 160 84 233 32M87 115 138 68M233 115 182 68" fill="none" stroke="#54483E" stroke-width="2" opacity=".6"/><circle cx="160" cy="84" r="11" fill="#925968"/>',
    'book': '<path d="M160 42Q122 15 72 30V101Q119 87 160 115Q201 87 248 101V30Q198 15 160 42Z" fill="currentColor" opacity=".92"/><path d="M160 42v73M89 47q32-3 56 13M89 64q32-3 56 13M175 60q24-16 56-13M175 77q24-16 56-13" fill="none" stroke="#504437" stroke-width="2" opacity=".7"/>',
    'sun': '<circle cx="160" cy="55" r="34" fill="currentColor"/><path d="M0 110Q74 61 159 107Q246 55 320 110V130H0Z" fill="currentColor" opacity=".25"/><path d="M160 4v10m0 83v10M109 55H99m112 0h10m-97-36-8-8m80 80 8 8m-8-80 8-8m-80 80-8 8" stroke="currentColor" stroke-width="2"/>',
    'garden': '<g stroke="#99B495" stroke-width="3" fill="none"><path d="M81 116V62m0 30-20-14m20 4 17-12M160 116V32m0 60-24-18m24 8 22-15M239 116V62m0 30-20-14m20 4 17-12"/></g><g fill="currentColor"><circle cx="81" cy="57" r="18"/><circle cx="160" cy="29" r="22"/><circle cx="239" cy="57" r="18"/></g><g fill="#fff" opacity=".4"><circle cx="81" cy="57" r="6"/><circle cx="160" cy="29" r="7"/><circle cx="239" cy="57" r="6"/></g>',
}

CSS = '''
<style>
.stApp {background:#111923;color:#F8F2E9;}
[data-testid="stHeader"] {background:transparent;}
.block-container {max-width:780px;padding-top:2.1rem;padding-bottom:2.5rem;}
.stApp h1,.stApp h2,.stApp h3,.stApp p,.stApp label {color:#F8F2E9;}
[data-testid="stTabs"] button {color:#F8F2E9;font-size:1rem;white-space:nowrap;}
[data-testid="stTabs"] [data-baseweb="tab-highlight"] {background:#E8C99A;}
.site-head{text-align:center;padding:.8rem 0 1.4rem;}
.site-head .eyebrow,.eyebrow{font-size:.72rem;letter-spacing:.19em;font-weight:650;color:#E8C99A;}
.site-head h1{font-size:clamp(1.8rem,6vw,2.6rem);margin:.3rem 0;}
.site-head p{font-size:.9rem;line-height:1.65;margin:.2rem 0;color:#D1D4D5;}
.scene{position:relative;overflow:hidden;text-align:center;border-radius:22px;padding:1.1rem 1rem 1.3rem;margin:.6rem 0 .85rem;border:1px solid #ffffff32;animation:appear .35s ease-out;}
.scene svg{display:block;width:min(100%,320px);height:120px;margin:0 auto .25rem;}
.scene h2{font-size:clamp(1.3rem,4.8vw,1.85rem);margin:.3rem 0;line-height:1.35;}
.scene p{max-width:550px;margin:.6rem auto 0;font-size:.95rem;line-height:1.8;word-break:keep-all;overflow-wrap:anywhere;}
.scene .eyebrow{color:inherit;}
.question-title{font-size:1.23rem;font-weight:700;line-height:1.6;margin:1rem 0 .25rem;word-break:keep-all;overflow-wrap:anywhere;}
[data-testid="stRadio"] [role="radiogroup"]{gap:.55rem;}
[data-testid="stRadio"] label[data-baseweb="radio"]{border:1px solid #FFFFFF30;background:#FFFFFF08;border-radius:13px;padding:.8rem .75rem;align-items:center;}
[data-testid="stRadio"] label[data-baseweb="radio"] p{line-height:1.55;word-break:keep-all;overflow-wrap:anywhere;}
.stButton button{border-radius:12px;min-height:2.8rem;font-weight:650;}
.stButton button[kind="primary"] p{color:#17202C;}
.stButton button[kind="primary"]:disabled p{color:#A1A8AF;}
[data-testid="stExpander"]{border-radius:12px;background:#ffffff06;}
.result-card{border:1px solid #ffffff40;background:#192431;border-radius:20px;padding:1.3rem;margin:.8rem 0;animation:appear .35s ease-out;}
.result-card h2,.result-card .type,.result-card .values{text-align:center;}
.result-card h2{margin:.15rem 0;font-size:1.75rem;}
.result-card .symbol{font-size:3.3rem;line-height:1.1;text-align:center;}
.result-card .type{font-weight:650;margin:.3rem 0;}
.result-card .values{color:#E8C99A;margin:.4rem 0 1.2rem;font-size:.88rem;}
.result-card p{line-height:1.75;word-break:keep-all;overflow-wrap:anywhere;}
.result-card .section-label{font-size:.75rem;font-weight:700;letter-spacing:.08em;color:#E8C99A;margin:1.05rem 0 .2rem;}
.swatch{display:inline-block;width:20px;height:20px;border-radius:50%;border:1px solid #ffffff80;vertical-align:middle;margin-right:.5rem;}
.reflect{border-top:1px solid #ffffff24;margin-top:1rem;padding-top:.25rem;}
@keyframes appear{from{opacity:.35;transform:translateY(5px)}to{opacity:1;transform:translateY(0)}}
@media(prefers-reduced-motion:reduce){.scene,.result-card{animation:none;}}
@media(max-width:600px){.block-container{padding:1.2rem .85rem 2rem}.site-head{padding:.5rem 0 1rem}.scene{padding:1rem .7rem}.scene svg{height:100px}.result-card{padding:1rem}[data-testid="stTabs"] button{font-size:.9rem;}}
</style>
'''


def scene_card(palette, eyebrow, title, text):
    upper, lower, accent, art = palette
    return (f'<div class="scene" style="color:{accent};background:radial-gradient(ellipse at 50% 0%,{accent}20,transparent 75%),linear-gradient(145deg,{upper},{lower});border-color:{accent}66">'
            f'<div class="eyebrow">{escape(eyebrow)}</div>'
            f'<svg viewBox="0 0 320 130" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
            '<g fill="currentColor" opacity=".5"><circle cx="35" cy="20" r="2"/><circle cx="275" cy="27" r="2"/><circle cx="54" cy="82" r="1.5"/><circle cx="263" cy="95" r="1.5"/></g>'
            f'{ART[art]}</svg><h2>{escape(title)}</h2>'
            + (f'<p>{escape(text)}</p>' if text else '') + '</div>')


def result_card(c, value, evidence):
    evidence_html = ''.join(f'<p>· {escape(e)}</p>' for e in evidence)
    return (f'<div class="result-card" style="border-color:{c["color"]}">'
            f'<div class="symbol" style="color:{c["color"]}">{escape(c["symbol"])}</div>'
            f'<h2>{escape(c["name"])}</h2><p class="type">{escape(c["title"])}</p>'
            f'<p class="values">{escape(c["values"])} · {value}/7점</p>'
            f'<p class="section-label">작품 속 인물 — 가치와 갈등</p><p>{escape(c["story"])}</p>'
            f'<p class="section-label">나의 응답과 연결되는 이유</p><p>{escape(c["match"])}</p>{evidence_html}'
            f'<p class="section-label">인물의 상징 색상</p><p><span class="swatch" style="background:{c["color"]}"></span>{c["color"]}</p>'
            f'<div class="reflect"><p class="section-label">작품에서 나의 삶으로</p><p>{escape(c["reflect"])}</p>'
            f'<p class="section-label">이런 시선으로 작품을 읽어 보세요</p><p>{escape(c["recommend"])}</p></div></div>')

# ── 4. 상태와 화면: 작품별 진행 상황/응답 분리 ──
def state_key(book_id, item):
    return f'classic_{book_id}_{item}'


def initialize(book_id):
    if state_key(book_id,'page') not in st.session_state:
        st.session_state[state_key(book_id,'page')] = -1
        st.session_state[state_key(book_id,'answers')] = [None]*7


def reset(book_id):
    st.session_state[state_key(book_id,'page')] = -1
    st.session_state[state_key(book_id,'answers')] = [None]*7
    for i in range(7):
        st.session_state.pop(state_key(book_id,f'choice_{i}'),None)


def go(book_id, page):
    st.session_state[state_key(book_id,'page')] = page


def save_choice(book_id, i):
    answers = list(st.session_state[state_key(book_id,'answers')])
    answers[i] = st.session_state[state_key(book_id,f'choice_{i}')]
    st.session_state[state_key(book_id,'answers')] = answers


def render_book(book_id):
    initialize(book_id)
    book = BOOKS[book_id]
    page = st.session_state[state_key(book_id,'page')]
    answers = st.session_state[state_key(book_id,'answers')]
    palette = book['questions'][page]['palette'] if 0 <= page < 7 else book['palette']
    accent = palette[2]
    # st.tabs는 모든 탭을 실행하므로 스타일은 작품별 컨테이너로 제한한다.
    scope = f'.st-key-book_{book_id}'
    scoped_css = (f'<style>{scope}{{background:linear-gradient(155deg,{palette[0]}28,{palette[1]}10);border-radius:20px;padding:.75rem;}}'
                  f'{scope} [data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked)'
                  f'{{border-color:{accent};background:{accent}22;}}'
                  f'{scope} .stButton button[kind="primary"]:not(:disabled){{background:{accent};border-color:{accent};color:#17202C;}}'
                  f'{scope} [data-testid="stProgress"] [role="progressbar"] > div{{background:{accent};}}</style>')
    with st.container(key=f'book_{book_id}'):
        st.markdown(scoped_css, unsafe_allow_html=True)
        if page == -1:
            st.markdown(scene_card(palette, book['english'], book['name'], book['theme']), unsafe_allow_html=True)
            st.caption(book['author'] + ' · 고전문학')
            st.write(book['intro'])
            with st.expander('등장인물 알아보기'):
                for c in book['characters'].values():
                    st.markdown(f"**{c['symbol']} {c['name']}**")
                    st.write(c['story'])
            st.caption('상황 선택형 4문항 · 인물 해석형 3문항 · 정답은 없습니다.')
            st.button('작품 속으로 →', key=state_key(book_id,'start'), on_click=go, args=(book_id,0), type='primary', use_container_width=True)
            return
        if 0 <= page < 7:
            q = book['questions'][page]
            kind = '상황 선택형' if page < 4 else '인물 해석형'
            st.caption(f'CHAPTER {page+1:02d} / 07 · {kind} · 응답 {sum(a is not None for a in answers)}/7')
            st.progress(sum(a is not None for a in answers)/7)
            st.markdown(scene_card(palette,book['english'],q['title'],q['scene']), unsafe_allow_html=True)
            st.markdown(f'<div class="question-title">Q{page+1}. {escape(q["prompt"])}</div>', unsafe_allow_html=True)
            choice_key = state_key(book_id,f'choice_{page}')
            # 화면에서 사라진 위젯은 Streamlit이 제거할 수 있으므로 별도 응답 목록을 유지한다.
            if choice_key not in st.session_state:
                st.session_state[choice_key] = answers[page]
            choice = st.radio('나의 선택',range(4),index=None,
                              format_func=lambda i: f'{"ABCD"[i]}. {q["options"][i][0]}',
                              key=choice_key, on_change=save_choice,args=(book_id,page),label_visibility='collapsed')
            prev,next_col = st.columns([1,2])
            prev.button('← 이전',key=state_key(book_id,'prev'),on_click=go,args=(book_id,page-1),use_container_width=True)
            next_col.button('결과 확인하기 ✦' if page==6 else '다음 질문 →',key=state_key(book_id,'next'),
                            disabled=choice is None,on_click=go,args=(book_id,page+1),type='primary',use_container_width=True)
            return
        if any(a is None for a in answers):
            st.warning('아직 응답하지 않은 질문이 있습니다.')
            st.button('미응답 질문으로 이동',key=state_key(book_id,'missing'),on_click=go,args=(book_id,answers.index(None)))
            return
        scores,winners = score_answers(book_id,answers)
        st.progress(1.0)
        st.caption('YOUR LITERARY CHARACTER · 마지막 장')
        st.subheader('나와 닮은 문학 속 인물')
        st.write('일곱 번의 선택에서 가장 자주 나타난 문학적 관점을 만나 보세요.')
        if len(winners)>1:
            st.info('공동 1위입니다. 여러 인물의 가치관에 공감한 결과이므로 모두 함께 보여 드립니다.')
        for k in winners:
            evidence = [f'Q{i+1} {q["title"]} — {q["options"][a][0]}' for i,(q,a) in enumerate(zip(book['questions'],answers)) if q['options'][a][1]==k]
            # 실제 선택 근거 중 앞의 두 개를 카드에 표시한다.
            st.markdown(result_card(book['characters'][k],scores[k],evidence[:2]),unsafe_allow_html=True)
        with st.expander('인물별 응답 점수 및 선택 근거 보기'):
            for k,value in sorted(scores.items(),key=lambda kv:-kv[1]):
                st.write(f"{book['characters'][k]['name']} · {value}/7점")
                st.progress(value/7)
            for i,(q,a) in enumerate(zip(book['questions'],answers)):
                st.markdown(f"**Q{i+1}. {q['title']}** · {book['characters'][q['options'][a][1]]['name']}")
                st.write(q['options'][a][0])
        st.caption('이 결과는 이번 응답을 인물에 대한 문학적 해석과 연결한 것이며, 실제 성격이나 심리 상태를 진단하지 않습니다. 다른 인물의 시선도 함께 탐구해 보세요.')
        st.button('← 마지막 질문으로 돌아가기',key=state_key(book_id,'back_result'),on_click=go,args=(book_id,6),use_container_width=True)
        st.button('처음부터 다시 하기',key=state_key(book_id,'reset'),on_click=reset,args=(book_id,),use_container_width=True)


def main():
    st.set_page_config(page_title='문학 속 또 다른 나 | 고전문학',page_icon='✦',layout='centered',initial_sidebar_state='collapsed')
    st.markdown(CSS,unsafe_allow_html=True)
    st.markdown('<div class="site-head"><div class="eyebrow">LITERATURE &amp; ME · CLASSICS</div><h1>문학 속 또 다른 나</h1><p>작품 속 인물의 선택을 이해하고, 나와 닮은 시선을 발견하는 시간.</p></div>',unsafe_allow_html=True)
    ids=list(BOOKS)
    tabs=st.tabs([BOOKS[k]['name'] for k in ids])
    for k,tab in zip(ids,tabs):
        with tab:
            render_book(k)
    st.divider()
    st.caption('문학동아리 체험 활동 · 응답은 현재 접속 세션에서만 사용하며 이 앱은 별도로 수집하거나 저장하지 않습니다. 문항과 결과는 활동을 위한 문학적 해석입니다.')


if __name__ == '__main__':
    main()
