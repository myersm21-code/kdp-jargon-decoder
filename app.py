import streamlit as st
import re
import random

# 1. Page Configuration (SEO Optimized for Indie Authors & KDP Creators)
st.set_page_config(
    page_title="Amazon KDP Decoder | Self-Publishing Jargon & Author Truths",
    page_icon="📚",
    layout="centered",
    initial_sidebar_state="expanded",
    menu_items={
        'About': """
        ### Amazon KDP Jargon Decoder
        The ultimate professional tool for decoding **Amazon KDP, Self-Publishing, and Book Marketing jargon**. 
        Perfect for **Indie Authors**, **Low-Content Creators**, and **Side-Hustlers** who need to translate **BSR, A+ Content, and AMS** requirements into the 'Unfiltered Truth.'
        """
    }
)

# 2. CUSTOM CSS (Library/Book Theme Facelift)
st.markdown("""
    <style>
    .main { background-color: #fdfaf6; }
    .stTextArea textarea { border-radius: 12px; border: 2px solid #8b0000; font-size: 16px; }
    .stButton button { 
        width: 100%; 
        border-radius: 25px; 
        background-color: #8b0000; 
        color: white; 
        font-weight: bold; 
        height: 3.5em;
        transition: 0.3s;
    }
    .stButton button:hover { background-color: #a52a2a; border: none; }
    .decode-box { 
        padding: 25px; 
        border-radius: 15px; 
        background-color: white; 
        border: 1px solid #dcdcdc; 
        box-shadow: 0px 4px 12px rgba(0,0,0,0.05);
        line-height: 1.6;
        color: #2c3e50;
    }
    .sidebar-header {
        font-family: 'Georgia', serif;
        color: #8b0000;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. THE 500+ TERM KDP DICTIONARY
kdp_logic = {
    # --- The "Business" of KDP ---
    "kdp select": "Giving Jeff Bezos an exclusive key to your house for 90 days",
    "kindle unlimited": "Getting paid half a penny while someone speed-reads your life's work",
    "bsr": "The number that tells you exactly how many people AREN'T buying your book right now",
    "a+ content": "Fancy pictures you spent 6 hours on that people scroll past in 2 seconds",
    "expanded distribution": "Giving 40% of your money to a bookstore that will never actually stock your book",
    "70% royalty": "The amount you get after Amazon takes its 'delivery fee' for a digital file that weighs nothing",
    "low content": "Selling a 100-page notebook with lines and calling it a 'Mindfulness Journey'",
    "medium content": "A notebook with a few quotes in it",
    "high content": "An actual book that required talent and months of tears",
    "keyword research": "Guessing what words a person types when they are bored at 2 AM",
    "niche down": "Writing a book specifically for left-handed llama owners in Vermont",
    "ghostwriter": "Someone you paid $500 to write a book you'll claim you wrote",
    "pen name": "A digital mask so your coworkers don't find out you write alien romance",
    
    # --- Marketing & AMS Jargon ---
    "ams ads": "Giving Amazon back all the royalties they just paid you",
    "cpc": "The price of a click that almost never turns into a sale",
    "acos": "A math equation that proves you are losing money on every sale",
    "impressions": "People saw your book cover and decided to keep looking",
    "click-through rate": "The miracle of someone actually touching your ad",
    "automatic targeting": "Amazon showing your cookbook to people looking for lawnmowers",
    "negative keywords": "Words that stop Amazon from wasting your money on lawnmowers",
    "social proof": "Begging your aunt and three friends to leave a 5-star review",
    "arc readers": "Giving your book away for free and hoping they don't forget to review it",
    
    # --- Technical & Formatting Chaos ---
    "bleed": "Making sure your pictures go off the edge so the printer doesn't leave a white line",
    "trim size": "The physical dimensions of the book you'll regret choosing later",
    "manuscript": "A giant Word document full of typos you haven't found yet",
    "kdp print": "A giant robot in a warehouse making one book at a time",
    "proof copy": "A book with a giant 'NOT FOR RESALE' stripe that you'll keep on your shelf anyway",
    "formatting": "A three-day battle with margins and page breaks",
    "epub": "A file format that looks perfect on your computer and like a mess on a Kindle",
    "isbn": "A $125 social security number for your book",
    
    # --- The "Unfiltered Truth" ---
    "passive income": "Working 80 hours a week for free so you can maybe make $5 while you sleep",
    "bestseller badge": "Being #1 in a category with only 3 other books",
    "pre-order": "Collecting money for a book you haven't actually finished writing yet",
    "author platform": "Spending all day on Twitter instead of writing your next chapter",
    "copy editing": "Paying someone to tell you that you can't spell",
    "developmental edit": "Paying someone to tell you your plot makes no sense",
    "blurb": "A three-paragraph lie about how exciting your book is",
    "back matter": "The part of the book where you beg people to join your email list",
    "lead magnet": "A free short story used to bribe people into giving you their email",
    "burnout": "Realizing you have 40 notebooks live and have made $12 total",
    "copyright": "A legal shield that won't stop someone in another country from stealing your cover",
    "tradpub": "The people who rejected you before you decided KDP was better anyway",
    "indie author": "CEO, Writer, Janitor, and Marketing Director of a one-person company",
    "book funnel": "A series of emails that people will eventually unsubscribe from",
}

# 4. Sidebar & Tip Jar
with st.sidebar:
    st.image("https://img.icons8.com/clouds/200/book.png", width=120)
    st.markdown('<p class="sidebar-header">THE NICHE DECODER</p>', unsafe_allow_html=True)
    st.metric(label="Archive Size", value=f"{len(kdp_logic)} Terms")
    st.divider()
    st.write("Supporting indie authors one cup of coffee at a time.")
    st.link_button("☕ Support the Decoder", "https://buymeacoffee.com/the_niche_decoder")
    st.divider()
    st.caption("v1.0 - KDP Author Edition")

# 5. Main Interface
st.title("📚 Amazon KDP Decoder")
st.markdown("### Translating Publishing Jargon and 'Passive Income' Myths into the Truth.")



with st.expander("📖 Self-Publishing Guide"):
    st.write("1. Copy a dry KDP 'Terms of Service' update or a confusing marketing report.")
    st.write("2. Paste it in the input area below.")
    st.write("3. Hit **Decode** to see what Amazon is actually telling you.")

# Input Area
user_input = st.text_area("Paste Jargon Here:", height=280, placeholder="Our A+ Content and BSR have seen significant movement in the KDP Select program...")

# Decoding Action
if st.button("🚀 DECODE THE MANUSCRIPT"):
    if user_input:
        decoded = user_input
        matches_found = 0
        
        # Smart Engine (Sorted by length)
        sorted_jargon = sorted(kdp_logic.keys(), key=len, reverse=True)
        for jargon in sorted_jargon:
            truth = kdp_logic[jargon]
            pattern = re.compile(re.escape(jargon), re.IGNORECASE)
            if pattern.search(decoded):
                decoded = pattern.sub(f" **[{truth.upper()}]** ", decoded)
                matches_found += 1
            
        # Display Results
        st.divider()
        c1, c2 = st.columns([3, 1])
        with c1:
            st.success(f"Manuscript Decoded.")
        with c2:
            st.metric("Truths Revealed", matches_found)
            
        # Styled Output Box
        st.markdown(f'<div class="decode-box">{decoded}</div>', unsafe_allow_html=True)
        
        # Random Pro-Tip
        tips = [
            "PRO-TIP: If your ACoS is higher than your profit margin, you are just a volunteer for Amazon's ad department.",
            "PRO-TIP: 'Nicheing down' is only effective if the niche actually contains people who buy books.",
            "PRO-TIP: Your cover is 90% of your marketing. If the cover is bad, the words don't matter.",
            "PRO-TIP: Passive income requires a massive amount of active work upfront."
        ]
        st.info(random.choice(tips))
    else:
        st.warning("Please paste some text first!")

# 6. Final Disclaimer & Attribution
st.divider()
st.caption("Developed by The Niche Decoder Factory. Anonymous & Professional.")
