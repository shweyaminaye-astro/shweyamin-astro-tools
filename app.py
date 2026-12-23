import streamlit as st
st.title("🔮 Shweyamin Astro Tools")
st.write("ကိုယ်ပိုင် အမည်ပေး၊ အခါပေးနှင့် ဟောစာတမ်း စနစ်")
from natal_chart import show_natal_chart
from horary_lost import show_horary
from naming_muhurta import show_naming, show_muhurta

st.set_page_config(page_title="မြန်မာ့နက္ခတ်ဗေဒင် စနစ်", page_icon="🔮", layout="wide")

st.sidebar.title("🔮 နက္ခတ်ဗေဒင် မီနူး")
menu = st.sidebar.radio(
    "အသုံးပြုလိုသော ကဏ္ဍကို ရွေးချယ်ပါ-",
    ("၁။ ဇာတာခွင်နှင့် ဟောစာတမ်း", "၂။ ပစ္စည်းပျောက် / လူပျောက်", "၃။ နက္ခတ်အမည်ပေး", "၄။ အခါပေး တွက်ချက်မှု")
)

if menu == "၁။ ဇာတာခွင်နှင့် ဟောစာတမ်း":
    show_natal_chart()

elif menu == "၂။ ပစ္စည်းပျောက် / လူပျောက်":
    show_horary()

elif menu == "၃။ နက္ခတ်အမည်ပေး":
    show_naming()

elif menu == "၄။ အခါပေး တွက်ချက်မှု":
    show_muhurta()
