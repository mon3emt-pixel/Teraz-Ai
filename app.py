import streamlit as st
import math
import matplotlib.pyplot as plt

# إعدادات الواجهة الفاخرة باسم Teraz AI
st.set_page_config(page_title="Teraz AI | طراز", page_icon="📐", layout="centered")

# دمج الشعار والاسم الجديد عبر التنسيق البصري الفخم (CSS)
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;700&family=Orbitron:wght@500;800&display=swap');
    
    .main { background-color: #0e0e0e; color: white; }
    h1 { font-family: 'Orbitron', 'Cairo', sans-serif; color: #d4af37 !important; font-weight: 800; letter-spacing: 2px; }
    h3, h4 { font-family: 'Cairo', sans-serif; color: #ffffff !important; }
    
    /* تصميم مخصص للأزرار لضمان ثباتها برمجياً وتفادي أخطاء النفق */
    .stButton>button {
        background: linear-gradient(135deg, #d4af37 0%, #aa841d 100%) !important;
        color: black !important; font-weight: bold !important; font-family: 'Cairo', sans-serif;
        border-radius: 12px !important; border: none !important; height: 48px; width: 100%;
        box-shadow: 0 4px 15px rgba(212, 175, 55, 0.2);
    }
    .stButton>button:hover { background: #ffffff !important; color: #0e0e0e !important; }
    </style>
    """, unsafe_allow_html=True)

if 'lang' not in st.session_state: st.session_state.lang = 'en'

with st.sidebar:
    st.markdown("### 🌐 Language / اللغة")
    if st.button("🔄 Swap Language / تبديل اللغة"):
        st.session_state.lang = 'ar' if st.session_state.lang == 'en' else 'en'
    st.markdown("---")
    st.markdown("### 📐 Teraz AI Ecosystem")
    st.caption("Next-Gen PropTech Platform")

LOCALIZATION = {
    'en': {
        'title': '📐 TERAZ AI', 'subtitle': 'Next-Gen Intelligent Engineering & BOQ Platform',
        'desc': 'The premium professional system utilizing AI & LiDAR simulations to generate automated 2D plans and itemized BOQs according to Saudi market metrics.',
        'step1': '📷 Step 1: Spatial Digital Twin (LiDAR Scan)', 'scan_btn': 'Initialize Spatial Scanning ⚡',
        'area': 'Total Area (m²)', 'height': 'Ceiling Height (m)', 'rooms': 'Rooms Count', 'toilets': 'Bathrooms Count',
        'step2': '🎨 Step 2: Architecture & Standard Spec', 'style': 'Design Style', 'quality': 'Material Grade',
        'calc_btn': 'Compute Executive BOQ & Layout 📊', 'budget': 'Total Estimated Budget (SAR)',
        'sec_elec': 'Smart Electrical & Lighting Systems', 'sec_plumb': 'Advanced Plumbing & Insulation',
        'sec_finish': 'Premium Floors, Paints & Ceilings', 'sec_hvac': 'HVAC Certified Cooling Solutions',
        'sec_smart': 'Smart Automation & Fine Wood Joinery', 'sec_decor': 'Wall Claddings & Logistics Management',
        'sec_contingency': 'Contingency Reserve Allowance (10%)', 'dl_btn': '📥 Export Official BOQ Document (CSV)'
    },
    'ar': {
        'title': '📐 تـيـراز TERAZ AI', 'subtitle': 'المنصة الرقمية الذكية لتوليد جداول الكميات والتصاميم',
        'desc': 'النظام الهندسي الأكثر ذكاءً الذي يوظف تقنيات الرؤية الحاسوبية لتوليد المساقط الأفقية وحساب الميزانيات بدقة متوافقة مع متطلبات السوق السعودي والـ SBC.',
        'step1': '📷 الخطوة 1: المسح الفراغي وتوليد التوأم الرقمي', 'scan_btn': 'بدء مسح الفراغ والتقاط الأبعاد الفورية ⚡',
        'area': 'إجمالي المساحة (م²)', 'height': 'الارتفاع الصافي (م)', 'rooms': 'عدد الغرف', 'toilets': 'عدد دورات المياه',
        'step2': '🎨 الخطوة 2: تحديد الهوية البصرية ومستوى الجودة', 'style': 'الطراز المعماري', 'quality': 'فئة المواد والمصنعيات',
        'calc_btn': 'توليد المخططات الهندسية واحتساب الميزانية 📊', 'budget': 'إجمالي الميزانية التقديرية للمشروع (ريال)',
        'sec_elec': 'أنظمة الإنارة والأعمال الكهربائية الذكية', 'sec_plumb': 'تمديدات السباكة المعتمدة والعزل المائي الصارم',
        'sec_finish': 'أعمال الأرضيات البورسلان، الدهانات والأسقف الجبسية', 'sec_hvac': 'منظومة التكييف والتبريد الفعالة والمطابقة للمواصفات',
        'sec_smart': 'حلول الأتمتة للمنزل الذكي، الأبواب والنوافذ الفاخرة', 'sec_decor': 'الديكورات الجدارية، بديل الخشب والخدمات اللوجستية',
        'sec_contingency': 'الاحتياطي المعتمد لمواجهة بنود الطوارئ (10%)', 'dl_btn': '📥 تحميل جدول الكميات الرسمي التفصيلي (Excel)'
    }
}

L = LOCALIZATION[st.session_state.lang]

# الواجهة الرئيسية بهوية Teraz
st.title(L['title'])
st.caption(L['subtitle'])
st.write(L['desc'])
st.markdown("---")

st.subheader(L['step1'])
scan_clicked = st.button(L['scan_btn'])
if scan_clicked:
    st.toast("LiDAR active...", icon="📟")

col1, col2 = st.columns(2)
with col1:
    area = st.number_input(L['area'], min_value=50.0, max_value=1000.0, value=150.0, key="area_inp")
    rooms = st.number_input(L['rooms'], min_value=1, max_value=20, value=5, key="rooms_inp")
with col2:
    height = st.number_input(L['height'], min_value=2.5, max_value=5.0, value=3.2, key="height_inp")
    toilets = st.number_input(L['toilets'], min_value=1, max_value=10, value=3, key="toilets_inp")

st.markdown("---")
st.subheader(L['step2'])

col3, col4 = st.columns(2)
with col3:
    style_opts = ['Modern', 'Neo-Classic', 'Bohemian'] if st.session_state.lang == 'en' else ['مودرن', 'نيو كلاسيك', 'بوهيمي']
    style = st.selectbox(L['style'], style_opts, key="style_sel")
with col4:
    quality_opts = ['Economic (SBC)', 'Luxury / VIP'] if st.session_state.lang == 'en' else ['اقتصادي (كود سعودي)', 'فاخر / VIP']
    quality = st.selectbox(L['quality'], quality_opts, key="qual_sel")

if st.button(L['calc_btn'], key="calc_action"):
    st.markdown("---")
    mult = 1.5 if 'VIP' in quality or 'فاخر' in quality else 1.0
    perimeter = math.sqrt(area) * 4
    wall_area = (perimeter * height) * 0.85
    
    t_elec = (perimeter * rooms * 15 * mult) + 12000
    t_plumb = (toilets * 4500 * mult) + 2500
    t_finish = (area * 1.1 * 120 * mult) + (wall_area * 50)
    t_hvac = 4000 * mult * 6
    t_fixed = 25000 * mult
    t_decor = 15000 * mult
    
    grand_total = (t_elec + t_plumb + t_finish + t_hvac + t_fixed + t_decor) * 1.1
    
    st.metric(label=L['budget'], value=f"{grand_total:,.2f} SAR" if st.session_state.lang=='en' else f"{grand_total:,.2f} ريال")
    
    # رسم الخريطة الكروكية ثنائية الأبعاد
    fig, ax = plt.subplots(figsize=(6, 3.5), facecolor='#0e0e0e')
    ax.set_facecolor('#0e0e0e')
    side = math.sqrt(area)
    ax.add_patch(plt.Rectangle((0, 0), side, side, fill=False, edgecolor='#d4af37', linewidth=3))
    ax.set_xlim(-1, side+1); ax.set_ylim(-1, side+1); ax.axis('off')
    st.pyplot(fig)
    
    # جدول البيانات المالي
    boq_data = {
        L['sec_elec']: t_elec, L['sec_plumb']: t_plumb, L['sec_finish']: t_finish,
        L['sec_hvac']: t_hvac, L['sec_smart']: t_fixed, L['sec_decor']: t_decor,
        L['sec_contingency']: grand_total * 0.1
    }
    st.table(boq_data)
    
    csv_content = "Section,Cost\n"
    for k, v in boq_data.items(): csv_content += f"{k},{v}\n"
    st.download_button(label=L['dl_btn'], data=csv_content, file_name="Teraz_AI_BOQ.csv", mime="text/csv")
