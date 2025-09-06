import streamlit as st
st.title('Trà Sữa CoTAI')
col1, col2 = st.columns(2)

with col1:
    st.image('https://i.imgur.com/lEpdPsT.jpeg')

with col2:
    size = st.radio('Kích cỡ', ('Nhỏ (30K)','Vừa (40K)','Lớn (50K)'), horizontal=True)
    st.write('Thêm')
    cola, colb = st.columns(2)
    with cola:
        sữa = st.checkbox('Sữa (5K)')
        cafe = st.checkbox('Cà phê (8K)')
    with colb:
        kem = st.checkbox('Kem (10k)')
        trứng = st.checkbox('Trứng (15k)')

thêm = []
giá_thêm = 0
if sữa:
    thêm.append("Sữa")
    giá_thêm += 5
if kem:
    thêm.append('Kem')
    giá_thêm += 10
if cafe:
    thêm.append('Cà phê')
    giá_thêm += 8

if trứng:
    thêm.append('Trứng')
    giá_thêm += 15


col3, col4 = st.columns(2)
with col3:
    topping_price = 5,5,6,7,8,10
    topping_list = 'Trân châu trắng (5k)', 'Trân châu đen (5k)', 'Thạch rau câu (6k)', 'Vải (7k)', 'Nhãn (8k)', 'Đào (10k)'
    topping = st.multiselect('Topping', topping_list)
with col4:
    n = st.number_input('Số lượng', min_value=1, max_value=2, step=1)
topping_money = sum(topping_price[i] for i in range(len(topping_list)) if topping_list[i] in topping)

notes = st.text_input('Ghi chú')

price = 0
if size == 'Nhỏ (30K)':
    size = 'Cỡ nhỏ'
    price = 30
elif size == 'Vừa (40K)':
    size = 'Cỡ vừa'
    price = 40
else: 
    size = 'Cỡ lớn'
    price = 50

money = (price + giá_thêm + topping_money)*n

if st.button('Đặt hàng', use_container_width=True):
    st.success(f'{size}')
    st.success(f'Thêm: {", ".join(thêm)}')
    st.success(f'Topping: {','.join(topping)}')
    st.success(f'{notes}')
    st.success(f'Số lượng: {n}')
    st.success(f'Thành tiền: {money}K')