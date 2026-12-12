import streamlit as st

st.set_page_config(page_title='문학 속 또 다른 나', page_icon='✦', layout='centered')

# 인물과 질문은 이 부분에서 수정할 수 있습니다.
CHARACTERS = {
    'prince': {'name':'어린 왕자', 'symbol':'✦', 'color':'#E8BE60', 'color_name':'별빛 금색', 'values':'호기심 · 진정성 · 성찰', 'description':'여러 별을 여행하며 어른들이 중요하게 여기는 것에 의문을 품고, 장미와의 관계를 다시 생각하는 인물입니다.', 'reason':'당연하게 여겨지는 기준을 다시 살펴보고, 경험을 통해 자신에게 중요한 것을 찾으려는 관점이 드러났습니다.'},
    'fox': {'name':'여우', 'symbol':'◆', 'color':'#D89060', 'color_name':'따뜻한 주황색', 'values':'신뢰 · 관계 · 책임', 'description':'어린 왕자에게 관계는 함께 보내는 시간과 정성으로 특별해진다는 사실을 알려 주는 인물입니다.', 'reason':'관계를 서두르기보다 시간을 들여 신뢰를 쌓고, 서로에게 책임을 다하는 태도를 중요하게 여겼습니다.'},
    'rose': {'name':'장미', 'symbol':'✿', 'color':'#D77D91', 'color_name':'장밋빛 분홍색', 'values':'애정 · 자존감 · 솔직함', 'description':'어린 왕자를 아끼지만 자존심 때문에 마음을 충분히 전하지 못하고, 이별을 앞두고 자신의 마음을 드러내는 인물입니다.', 'reason':'관계에서 자신의 감정과 바람을 중요하게 살피고, 그 마음을 표현하는 문제에 관심을 보였습니다.'},
    'pilot': {'name':'비행사', 'symbol':'☾', 'color':'#8DAFD6', 'color_name':'하늘빛 파란색', 'values':'이해 · 공감 · 상상력', 'description':'사막에서 어린 왕자를 만나 그의 이야기를 듣고, 어린 시절의 상상력과 잊고 있던 삶의 의미를 되돌아보는 인물입니다.', 'reason':'다른 존재의 관점을 이해하고, 익숙한 생각을 새로운 시각에서 바라보려는 태도가 드러났습니다.'},
}

QUESTIONS = [
    {'kind':'상황 선택형', 'scene':'어린 왕자는 여러 별을 여행하며 권력, 칭찬, 소유를 중요하게 생각하는 어른들을 만납니다.', 'question':'주변 사람들이 모두 중요하다고 여기는 목표가 나에게는 의미 있게 느껴지지 않는다면?', 'options':[
        ('그 목표가 정말 중요한지 스스로 질문하고 다른 가능성을 찾아본다.', 'prince'),
        ('그 목표가 내가 소중히 여기는 관계에 어떤 영향을 주는지 생각한다.', 'fox'),
        ('내가 진정으로 원하고 소중하게 느끼는 것을 먼저 확인한다.', 'rose'),
        ('사람들이 왜 그 목표를 중요하게 여기는지 각자의 관점에서 살펴본다.', 'pilot')]},
    {'kind':'상황 선택형', 'scene':'장미는 어린 왕자를 아끼면서도 자존심 때문에 마음과 다른 말을 하곤 합니다.', 'question':'소중한 친구가 자신의 마음을 잘 표현하지 못해 오해가 생긴다면?', 'options':[
        ('시간을 들여 대화하고 서로의 신뢰를 다시 쌓는다.', 'fox'),
        ('내가 느낀 서운함과 소중한 마음을 솔직하게 표현한다.', 'rose'),
        ('친구의 말 뒤에 어떤 마음과 사정이 있었는지 생각한다.', 'pilot'),
        ('무엇이 오해를 만들었는지 돌아보고 관계의 의미를 다시 생각한다.', 'prince')]},
    {'kind':'상황 선택형', 'scene':'비행사는 어릴 때 그린 그림을 어른들이 제대로 이해하지 못하자 그림 그리기를 포기했던 경험이 있습니다.', 'question':'내가 만든 작품이나 생각을 사람들이 잘 이해하지 못한다면?', 'options':[
        ('다른 사람의 평가와 별개로 나에게 의미 있는 표현을 지킨다.', 'rose'),
        ('서로 다른 시각에서 어떻게 보이는지 이야기해 본다.', 'pilot'),
        ('익숙한 표현에 얽매이지 않고 새로운 방법을 탐색한다.', 'prince'),
        ('가까운 사람과 시간을 보내며 서로의 생각을 알아 간다.', 'fox')]},
    {'kind':'상황 선택형', 'scene':'어린 왕자는 지구에서 수많은 장미를 보고 자신의 장미가 유일하지 않다는 사실에 당황합니다.', 'question':'내가 특별하다고 생각했던 것이 다른 사람에게는 평범한 것임을 알게 된다면?', 'options':[
        ('나와 다른 사람이 특별함을 느끼는 기준이 어떻게 다른지 생각한다.', 'pilot'),
        ('그 경험을 통해 내가 생각했던 특별함의 의미를 다시 찾아본다.', 'prince'),
        ('그것과 함께 보낸 시간과 내가 기울인 정성을 떠올린다.', 'fox'),
        ('남들이 어떻게 보든 그것이 내게 어떤 감정을 주는지 살핀다.', 'rose')]},
    {'kind':'인물 해석형', 'scene':'여우는 어린 왕자와 조금씩 가까워지며 관계가 만들어지는 과정을 알려 줍니다.', 'question':'여우와 어린 왕자의 만남에서 가장 의미 있다고 생각하는 것은?', 'options':[
        ('새로운 만남을 통해 이전에는 몰랐던 가치를 발견한 점', 'prince'),
        ('서로에게 특별한 존재가 되기까지 시간과 책임이 필요하다는 점', 'fox'),
        ('누군가를 특별히 여기며 자신의 애정을 알아차리게 된 점', 'rose'),
        ('서로 다른 존재가 상대의 관점을 알아 가는 점', 'pilot')]},
    {'kind':'인물 해석형', 'scene':'어린 왕자는 장미와 갈등을 겪고 떠나지만, 여행을 통해 장미가 자신에게 어떤 존재인지 돌아봅니다.', 'question':'어린 왕자와 장미의 관계를 통해 가장 중요하게 바라보게 된 것은?', 'options':[
        ('마음을 나누는 관계에는 지속적인 관심과 책임이 필요하다는 점', 'fox'),
        ('애정이 있더라도 마음을 제대로 표현하지 않으면 오해가 생긴다는 점', 'rose'),
        ('상대방이 표현하는 방식과 그 안에 담긴 마음을 구분해야 한다는 점', 'pilot'),
        ('새로운 경험을 통해 이전의 판단을 바꿀 수 있다는 점', 'prince')]},
    {'kind':'인물 해석형', 'scene':'비행사는 어린 왕자와의 만남을 통해 어른들의 기준으로는 설명하기 어려운 것들을 다시 바라봅니다.', 'question':'이 작품이 삶의 중요한 가치를 전달하는 방식에서 가장 인상 깊은 것은?', 'options':[
        ('자신이 진정으로 소중하게 느끼는 마음을 되돌아보게 하는 점', 'rose'),
        ('상상력과 다른 존재의 시선을 통해 익숙한 세상을 새롭게 보는 점', 'pilot'),
        ('당연해 보이는 삶의 기준에 질문을 던지게 하는 점', 'prince'),
        ('소중한 관계가 일상의 관심과 책임에서 비롯됨을 보여 주는 점', 'fox')]},
]


def score_answers(answers):
    """각 선택지에 연결된 인물에게 1점씩 부여합니다. 동점은 모두 반환합니다."""
    if len(answers) != len(QUESTIONS) or any(a not in range(4) for a in answers):
        raise ValueError('7개 질문에 모두 응답해야 합니다.')
    scores = dict.fromkeys(CHARACTERS, 0)
    for question, choice in zip(QUESTIONS, answers):
        scores[question['options'][choice][1]] += 1
    highest = max(scores.values())
    return scores, [key for key, score in scores.items() if score == highest]


def reset():
    for i in range(len(QUESTIONS)):
        st.session_state.pop(f'prince_q{i}', None)
    st.session_state.pop('prince_result', None)


st.markdown('''<style>
.stApp {background: radial-gradient(ellipse at 20% 0%, #243B60 0%, #101D35 55%, #0C172A 100%); color: #F7F1E5;}
[data-testid="stHeader"] {background: transparent;}
.block-container {max-width: 820px; padding-top: 2.6rem; padding-bottom: 3rem;}
h1,h2,h3 {color: #F7F1E5 !important;}
p, label, [data-testid="stCaptionContainer"] {color: #E4E5E8 !important;}
[data-testid="stTabs"] button {color: #F7F1E5; font-size: 1rem;}
[data-testid="stForm"] {background: rgba(15,29,51,.75); border: 1px solid #405473; border-radius: 18px; padding: 1.25rem;}
[data-testid="stExpander"] {background: #182945; border-radius: 12px;}
[data-testid="stExpander"] summary {color: #F7F1E5;}
.stButton button, .stFormSubmitButton button {border: 1px solid #E8BE60; border-radius: 9px; font-weight: 600;}
.hero {text-align:center; padding: 1.8rem .75rem 2.1rem;}
.hero .stars {color:#E8BE60; font-size:1.45rem; letter-spacing:.55em;}
.hero .eyebrow {color:#E8BE60; letter-spacing:.18em; font-size:.75rem; margin:1rem 0;}
.hero h1 {font-size:clamp(2rem, 6vw, 3rem); margin:.4rem 0;}
.hero p {font-size:.95rem; line-height:1.8;}
.result-card {border:1px solid #526783; border-radius:16px; padding:1.3rem; margin:1rem 0; background:#192C49;}
.result-card .symbol {font-size:2.5rem; line-height:1.2;}
.result-card h3 {margin: .3rem 0;}
.result-card p {line-height:1.7;}
.swatch {display:inline-block; width:.85rem;height:.85rem;border-radius:50%;margin-right:.4rem;vertical-align:middle;}
@media (max-width:600px) {.block-container {padding: 1.1rem .9rem 2rem;} [data-testid="stForm"]{padding:.75rem;} .hero{padding:1rem 0;}}
</style>''', unsafe_allow_html=True)

st.markdown('''<div class="hero"><div class="stars">✧ ✦ ✧</div><div class="eyebrow">LITERATURE &amp; ME</div><h1>문학 속 또 다른 나</h1><p>작품 속 인물의 선택을 이해하고,<br>나와 닮은 시선을 발견하는 시간.</p></div>''', unsafe_allow_html=True)

little, almond, third = st.tabs(['✦ 어린 왕자', '아몬드', '세 번째 작품'])

with little:
    st.header('어린 왕자')
    st.caption('앙투안 드 생텍쥐페리 · 관계와 삶의 본질')
    st.write('사막에 불시착한 비행사는 작은 별에서 온 어린 왕자를 만납니다. 어린 왕자는 여러 별을 여행하고 지구에서 여우를 만나며, 자신의 장미가 왜 특별한 존재인지를 깨닫습니다. 이 작품은 관계와 책임, 그리고 우리가 중요하게 여기는 가치에 대해 질문합니다.')
    with st.expander('등장인물 알아보기', expanded=False):
        for character in CHARACTERS.values():
            st.markdown(f"**{character['symbol']} {character['name']}**")
            st.write(character['description'])
    st.divider()
    st.subheader('캐릭터 탐구 활동')
    st.write('작품 속 상황을 읽고 자신의 생각에 가장 가까운 답을 골라 주세요. 정답은 없습니다.')
    st.caption('상황 선택형 4문항 · 인물 해석형 3문항 · 총 7문항')
    with st.form('little_prince_quiz'):
        answers = []
        for i, q in enumerate(QUESTIONS):
            st.markdown(f"**QUESTION {i+1:02d} · {q['kind']}**")
            st.caption(q['scene'])
            answers.append(st.radio(q['question'], range(4), index=None,
                         format_func=lambda k, q=q: q['options'][k][0], key=f'prince_q{i}'))
            if i < len(QUESTIONS)-1:
                st.divider()
        submitted = st.form_submit_button('나와 닮은 인물 확인하기', type='primary', use_container_width=True)
    if submitted:
        if any(a is None for a in answers):
            st.session_state.pop('prince_result', None)
            st.warning('응답하지 않은 문항이 있어요: ' + ', '.join(str(i+1)+'번' for i,a in enumerate(answers) if a is None))
        else:
            st.session_state.prince_result = score_answers(answers)
    if 'prince_result' in st.session_state:
        scores, winners = st.session_state.prince_result
        st.divider()
        st.subheader('나와 닮은 문학 속 인물')
        if len(winners) > 1:
            st.info('가장 높은 점수를 받은 인물이 여러 명입니다. 각각의 해석을 살펴보세요.')
        for key in winners:
            c = CHARACTERS[key]
            st.markdown(f'''<div class="result-card"><div class="symbol" style="color:{c['color']}">{c['symbol']}</div><h3>{c['name']}</h3><p style="font-weight:600">{c['values']}</p><p>{c['description']}</p><p><b>매칭 이유</b><br>{c['reason']}</p><p><span class="swatch" style="background:{c['color']}"></span>{c['color_name']}</p></div>''', unsafe_allow_html=True)
        with st.expander('인물별 응답 점수 보기'):
            for key, value in scores.items():
                st.write(f"{CHARACTERS[key]['name']} · {value}/7")
                st.progress(value/7)
        st.caption('이 결과는 7개 응답을 작품에 대한 하나의 해석과 연결한 것입니다. 성격 검사나 정해진 정답이 아닙니다. 응답을 수정하면 결과 확인 버튼을 다시 눌러 주세요.')
    st.button('처음부터 다시 하기', on_click=reset, use_container_width=True)

with almond:
    st.header('아몬드')
    st.info('아직 준비 중인 작품입니다. 현재는 어린 왕자 탭에서 활동할 수 있습니다.')

with third:
    st.header('세 번째 작품')
    st.info('작품 선정 후 활동을 추가할 예정입니다.')

st.divider()
st.caption('문학동아리 체험 활동 · 응답은 현재 접속 세션에서만 사용하며 별도로 수집하거나 저장하지 않습니다. 문항과 상징 색상은 활동을 위해 구성한 해석입니다.')
