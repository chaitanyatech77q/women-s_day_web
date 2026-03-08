import { useState, useEffect, useRef } from "react";

const GlobalStyles = () => {
  useEffect(() => {
    const style = document.createElement("style");
    style.textContent = `
      @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400;1,700&family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400&family=Cinzel:wght@400;600&display=swap');
      * { box-sizing: border-box; margin: 0; padding: 0; }
      html { scroll-behavior: smooth; }
      body { overflow-x: hidden; }
      @keyframes petalFall {
        0% { transform: translateY(-50px) rotate(0deg) scale(1); opacity: 1; }
        80% { opacity: 0.7; }
        100% { transform: translateY(105vh) rotate(900deg) scale(0.5); opacity: 0; }
      }
      @keyframes shimmerGold {
        0%,100% { background-position: -300% center; }
        50% { background-position: 300% center; }
      }
      @keyframes float {
        0%,100% { transform: translateY(0px); }
        50% { transform: translateY(-18px); }
      }
      @keyframes pulse-glow {
        0%,100% { box-shadow: 0 0 20px rgba(201,24,74,0.2), 0 0 60px rgba(212,175,55,0.1); }
        50% { box-shadow: 0 0 40px rgba(201,24,74,0.5), 0 0 100px rgba(212,175,55,0.2); }
      }
      @keyframes spin { to { transform: rotate(360deg); } }
      @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(40px); }
        to { opacity: 1; transform: translateY(0); }
      }
      @keyframes ripple {
        0% { transform: scale(0.95); opacity: 1; }
        100% { transform: scale(1.5); opacity: 0; }
      }
      @keyframes slideInRight {
        from { opacity: 0; transform: translateX(60px); }
        to { opacity: 1; transform: translateX(0); }
      }
      @keyframes borderRotate {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
      }
      .shimmer-text {
        background: linear-gradient(90deg, #D4AF37 0%, #fff5e0 25%, #D4AF37 50%, #C9184A 75%, #D4AF37 100%);
        background-size: 300% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: shimmerGold 5s linear infinite;
      }
      .float-anim { animation: float 4s ease-in-out infinite; }
      .pulse-anim { animation: pulse-glow 3s ease-in-out infinite; }
      .fade-in-up { animation: fadeInUp 1s ease forwards; }
      .slide-in { animation: slideInRight 0.8s ease forwards; }
      .upload-card {
        transition: transform 0.35s cubic-bezier(0.4,0,0.2,1), box-shadow 0.35s ease, border-color 0.35s ease;
        cursor: pointer;
      }
      .upload-card:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: 0 30px 60px rgba(201,24,74,0.3), 0 0 0 1px rgba(212,175,55,0.4);
      }
      .nav-btn {
        transition: all 0.3s ease;
      }
      .nav-btn:hover {
        background: rgba(201,24,74,0.3) !important;
        border-color: #C9184A !important;
        transform: scale(1.1);
      }
      .carousel-dot {
        transition: all 0.4s ease;
        cursor: pointer;
        border: none;
      }
      .woman-card {
        animation: fadeInUp 0.6s ease forwards;
      }
      .capability-card {
        transition: all 0.3s ease;
      }
      .capability-card:hover {
        transform: translateY(-6px);
        background: rgba(201,24,74,0.12) !important;
        border-color: rgba(201,24,74,0.4) !important;
      }
    `;
    document.head.appendChild(style);
    return () => style.remove();
  }, []);
  return null;
};

const INDIAN_WOMEN = [
  { name: "Indira Gandhi", title: "Iron Lady of India", role: "1st Female Prime Minister", years: "1917 – 1984", fact: "Governed India for over 15 years with unmatched political acumen, led the nation through war, and shattered every glass ceiling in Indian politics.", quote: "You cannot shake hands with a clenched fist.", emoji: "👑", img: "https://upload.wikimedia.org/wikipedia/commons/thumb/9/9a/Indira_Gandhi.jpg/400px-Indira_Gandhi.jpg", accent: "#8B0000" },
  { name: "Kalpana Chawla", title: "Daughter of the Stars", role: "First Indian Woman in Space", years: "1962 – 2003", fact: "Logged 376 hours in space across two missions. Born in Karnal, Haryana, she proved that the sky is not the limit — it's just the beginning.", quote: "The path from dreams to success does exist. May you have the vision to find it, the courage to get on to it, and the perseverance to follow it.", emoji: "🚀", img: "https://upload.wikimedia.org/wikipedia/commons/thumb/4/42/Kalpana_Chawla%2C_NASA_photo_portrait_in_orange_suit.jpg/440px-Kalpana_Chawla%2C_NASA_photo_portrait_in_orange_suit.jpg", accent: "#1a3a8f" },
  { name: "Mary Kom", title: "Magnificent Mary", role: "6× World Boxing Champion", years: "1983 – Present", fact: "Mother of three children, Olympic bronze medalist, and six-time World Amateur Boxing Champion. Her story is India's greatest underdog triumph.", quote: "I am not a phenomenon. I am the result of hard work.", emoji: "🥊", img: "https://upload.wikimedia.org/wikipedia/commons/thumb/f/f2/Mary_Kom_at_the_2012_Olympics_cropped.jpg/440px-Mary_Kom_at_the_2012_Olympics_cropped.jpg", accent: "#1a5c2a" },
  { name: "Mother Teresa", title: "Saint of Calcutta", role: "Nobel Peace Prize Laureate", years: "1910 – 1997", fact: "Spent 45 years in the streets of Kolkata serving the poorest. Founded Missionaries of Charity, which today serves millions in 139 countries.", quote: "If you judge people, you have no time to love them.", emoji: "🕊️", img: "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d6/Mother_Teresa_%281%29.jpg/440px-Mother_Teresa_%281%29.jpg", accent: "#0a4d6b" },
  { name: "Lata Mangeshkar", title: "Nightingale of India", role: "Legendary Playback Singer", years: "1929 – 2022", fact: "Recorded over 30,000 songs in 36 languages across 8 decades. Her voice is India's soul, a treasure that will echo through eternity.", quote: "Music is a divine art, to be used not for happiness, but to elevate humanity.", emoji: "🎵", img: "https://upload.wikimedia.org/wikipedia/commons/thumb/9/9f/Lata_Mangeshkar.jpg/440px-Lata_Mangeshkar.jpg", accent: "#5c1a70" },
  { name: "Savitribai Phule", title: "Mother of Education", role: "Pioneer of Women's Education", years: "1831 – 1897", fact: "Opened India's first school for girls in 1848, defying violent societal opposition. She is the beacon of women's liberation in modern India.", quote: "Education is the supreme blessing for women. Go forth and get educated.", emoji: "📚", img: "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c5/Savitribai_Phule.jpg/440px-Savitribai_Phule.jpg", accent: "#7a3500" },
  { name: "Sudha Murthy", title: "Compassionate Visionary", role: "Philanthropist & Bestselling Author", years: "1950 – Present", fact: "India's first female engineer at TELCO, Chairperson of Infosys Foundation. Built 75,000+ toilets, 16,000+ libraries, and transformed countless lives.", quote: "Wealth is not only about money — real wealth lies in our values, our compassion.", emoji: "❤️", img: "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8d/Sudha_Murthy.jpg/440px-Sudha_Murthy.jpg", accent: "#1a5040" },
  { name: "PT Usha", title: "The Payyoli Express", role: "India's Sprint Legend", years: "1964 – Present", fact: "Won 4 gold medals at the 1986 Asian Games. She missed the 1984 Olympic medal by 1/100th of a second — yet became India's greatest athlete.", quote: "Success comes only to those who dare to attempt.", emoji: "🏃‍♀️", img: "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5a/PT_Usha_in_2023_%28cropped%29.jpg/440px-PT_Usha_in_2023_%28cropped%29.jpg", accent: "#8B0020" },
];

const CAPABILITIES = [
  { icon: "💪", title: "Unbreakable Strength", desc: "She carried the weight of the world while making it look effortless. Her resilience is the silent foundation you stand on." },
  { icon: "❤️", title: "Boundless Love", desc: "Her love asks for nothing, yet gives everything. It is the most powerful and pure force you will ever encounter." },
  { icon: "🌟", title: "Ageless Wisdom", desc: "In her words — spoken and unspoken — lies a lifetime of lessons that no university on earth could ever teach." },
  { icon: "🛡️", title: "Fierce Protection", desc: "She is your first guardian, your safe harbor in every storm, the one who would move mountains for your smile." },
  { icon: "✨", title: "Timeless Grace", desc: "Through hardship and joy alike, she carries herself with a dignity and poise that is her greatest gift to the world." },
  { icon: "🌺", title: "Sacred Sacrifice", desc: "Every dream you pursue was watered by her quiet sacrifices — given joyfully, never counted, never regretted." },
];

const FALLBACK_QUOTES = [
  "In her eyes lies the universe — a galaxy of sacrifices given freely, a cosmos of love that knows no boundary.",
  "She carries the weight of the world in her heart, yet her arms remain open, warm, and ever welcoming.",
  "Like a river, she finds her way through every obstacle — nurturing life wherever she flows, quietly, brilliantly.",
  "Her strength is the quiet kind — the kind that holds everything together when the world tries to pull it apart.",
  "She is not just a woman; she is a force of nature — patient as the earth, passionate as fire, boundless as the sky.",
];

const SLOT_LABELS = ["Her Smile 🌸", "Her Strength 💪", "Her Grace 🌺", "Her Story ✨", "Her Legacy 👑"];

function ImageSlot({ index, img, onUpload }) {
  const inputRef = useRef(null);
  return (
    <div
      className="upload-card"
      onClick={() => inputRef.current?.click()}
      style={{
        borderRadius: "20px",
        border: `1px dashed ${img.preview ? "rgba(212,175,55,0.5)" : "rgba(212,175,55,0.25)"}`,
        overflow: "hidden",
        aspectRatio: "3/4",
        position: "relative",
        background: "rgba(255,255,255,0.03)",
        backdropFilter: "blur(12px)",
      }}
    >
      <input ref={inputRef} type="file" accept="image/*" style={{ display: "none" }} onChange={(e) => onUpload(index, e)} />
      {img.preview ? (
        <>
          <img src={img.preview} alt="" style={{ width: "100%", height: "100%", objectFit: "cover", display: "block" }} />
          <div style={{ position: "absolute", inset: 0, background: "linear-gradient(to top, rgba(10,0,8,0.97) 0%, rgba(10,0,8,0.5) 45%, rgba(10,0,8,0.1) 100%)" }} />
          <div style={{ position: "absolute", top: "12px", right: "12px", width: "30px", height: "30px", borderRadius: "50%", background: "#C9184A", display: "flex", alignItems: "center", justifyContent: "center", fontSize: "13px", fontWeight: 700, color: "#fff", fontFamily: "Cinzel" }}>{index + 1}</div>
          <div style={{ position: "absolute", bottom: 0, left: 0, right: 0, padding: "20px 16px" }}>
            <div style={{ fontSize: "10px", letterSpacing: "4px", color: "#D4AF37", textTransform: "uppercase", marginBottom: "8px", fontFamily: "Cinzel" }}>{SLOT_LABELS[index]}</div>
            {img.loading ? (
              <div style={{ display: "flex", alignItems: "center", gap: "10px" }}>
                <div style={{ width: "16px", height: "16px", border: "2px solid #C9184A", borderTopColor: "transparent", borderRadius: "50%", animation: "spin 0.8s linear infinite", flexShrink: 0 }} />
                <span style={{ fontSize: "12px", color: "#f5d0d8", fontStyle: "italic", fontFamily: "'Cormorant Garamond'" }}>Crafting her tribute...</span>
              </div>
            ) : img.quote ? (
              <p style={{ fontFamily: "'Cormorant Garamond', serif", fontSize: "13px", fontStyle: "italic", lineHeight: 1.7, color: "#fff", animation: "fadeInUp 0.8s ease forwards" }}>"{img.quote}"</p>
            ) : null}
          </div>
        </>
      ) : (
        <div style={{ position: "absolute", inset: 0, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", padding: "24px", gap: "14px" }}>
          <div style={{ width: "64px", height: "64px", borderRadius: "50%", border: "1px solid rgba(212,175,55,0.3)", display: "flex", alignItems: "center", justifyContent: "center", fontSize: "26px", background: "rgba(201,24,74,0.08)", position: "relative" }}>
            📸
            <div style={{ position: "absolute", inset: -4, borderRadius: "50%", border: "1px solid rgba(212,175,55,0.15)", animation: "ripple 2s ease-in-out infinite" }} />
          </div>
          <div style={{ textAlign: "center" }}>
            <div style={{ fontFamily: "'Playfair Display', serif", fontSize: "15px", color: "#D4AF37", marginBottom: "6px" }}>{SLOT_LABELS[index]}</div>
            <div style={{ fontSize: "11px", color: "rgba(245,208,216,0.4)", letterSpacing: "2px", textTransform: "uppercase" }}>Photo {index + 1} of 5</div>
            <div style={{ fontSize: "11px", color: "rgba(245,208,216,0.3)", marginTop: "8px" }}>Click to upload</div>
          </div>
        </div>
      )}
    </div>
  );
}

export default function WomensDayWebsite() {
  const [images, setImages] = useState(() => Array.from({ length: 5 }, () => ({ file: null, preview: null, quote: null, loading: false })));
  const [carouselIdx, setCarouselIdx] = useState(0);
  const [petals, setPetals] = useState([]);
  const autoRef = useRef(null);
  const prevIdx = useRef(0);

  useEffect(() => {
    setPetals(Array.from({ length: 18 }, (_, i) => ({
      id: i, left: Math.random() * 100, size: Math.random() * 18 + 10,
      dur: Math.random() * 12 + 10, delay: Math.random() * 15,
      sym: ["🌸", "🌺", "🌹", "✨", "💫", "🌷"][Math.floor(Math.random() * 6)]
    })));
  }, []);

  useEffect(() => {
    autoRef.current = setInterval(() => setCarouselIdx(p => (p + 1) % INDIAN_WOMEN.length), 5000);
    return () => clearInterval(autoRef.current);
  }, []);

  const handleUpload = (index, e) => {
    const file = e.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = async (ev) => {
      const dataUrl = ev.target.result;
      const base64 = dataUrl.split(",")[1];
      setImages(prev => { const n = [...prev]; n[index] = { ...n[index], file, preview: dataUrl, loading: true, quote: null }; return n; });
      try {
        const res = await fetch("https://api.anthropic.com/v1/messages", {
          method: "POST", headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            model: "claude-sonnet-4-20250514", max_tokens: 1000,
            messages: [{ role: "user", content: [
              { type: "image", source: { type: "base64", media_type: file.type, data: base64 } },
              { type: "text", text: "You are a renowned poet writing for a Women's Day tribute. Study this image carefully — observe the expression, the mood, the light, the person's energy and soul. Write a single, deeply moving, poetic tribute (2–3 sentences) that captures what you see in this image. Celebrate feminine strength, grace, and love. Make it personal, evocative, and unforgettable. Return ONLY the tribute text, no labels or formatting." }
            ]}]
          })
        });
        const data = await res.json();
        const quote = data.content?.[0]?.text || FALLBACK_QUOTES[index];
        setImages(prev => { const n = [...prev]; n[index] = { ...n[index], loading: false, quote }; return n; });
      } catch {
        setImages(prev => { const n = [...prev]; n[index] = { ...n[index], loading: false, quote: FALLBACK_QUOTES[index] }; return n; });
      }
    };
    reader.readAsDataURL(file);
  };

  const navigate = (dir) => { clearInterval(autoRef.current); setCarouselIdx(p => (p + dir + INDIAN_WOMEN.length) % INDIAN_WOMEN.length); };
  const cur = INDIAN_WOMEN[carouselIdx];
  const uploadedCount = images.filter(i => i.preview).length;

  return (
    <div style={{ fontFamily: "'Cormorant Garamond', serif", background: "#080005", minHeight: "100vh", overflowX: "hidden", color: "#f5e6e8" }}>
      <GlobalStyles />

      {/* Floating Petals */}
      {petals.map(p => (
        <div key={p.id} style={{ position: "fixed", top: "-40px", left: `${p.left}%`, fontSize: `${p.size}px`, animation: `petalFall ${p.dur}s linear ${p.delay}s infinite`, pointerEvents: "none", zIndex: 0 }}>{p.sym}</div>
      ))}

      {/* ═══ HERO ═══ */}
      <section style={{ minHeight: "100vh", background: "radial-gradient(ellipse at 30% 50%, #3d0025 0%, #1a000f 40%, #080005 80%)", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", position: "relative", overflow: "hidden", padding: "60px 24px", textAlign: "center" }}>
        <div style={{ position: "absolute", width: "700px", height: "700px", borderRadius: "50%", border: "1px solid rgba(212,175,55,0.07)", top: "50%", left: "50%", transform: "translate(-50%,-50%)" }} />
        <div style={{ position: "absolute", width: "500px", height: "500px", borderRadius: "50%", border: "1px solid rgba(212,175,55,0.1)", top: "50%", left: "50%", transform: "translate(-50%,-50%)" }} />
        <div style={{ position: "absolute", width: "300px", height: "300px", borderRadius: "50%", border: "1px solid rgba(212,175,55,0.15)", top: "50%", left: "50%", transform: "translate(-50%,-50%)" }} />
        <div style={{ position: "absolute", top: 0, left: 0, right: 0, height: "3px", background: "linear-gradient(90deg, transparent, #D4AF37, #C9184A, #D4AF37, transparent)" }} />

        <div style={{ position: "relative", zIndex: 1, maxWidth: "900px" }}>
          <div style={{ fontSize: "13px", letterSpacing: "8px", color: "#D4AF37", marginBottom: "24px", textTransform: "uppercase", fontFamily: "Cinzel" }} className="fade-in-up">✦ &nbsp; 8 March 2026 &nbsp; ✦</div>
          <div style={{ fontSize: "clamp(72px, 14vw, 160px)", lineHeight: 0.9, fontFamily: "'Playfair Display', serif", fontWeight: 700, marginBottom: "8px" }}>
            <div className="shimmer-text" style={{ display: "block" }}>Happy</div>
          </div>
          <div style={{ fontSize: "clamp(72px, 14vw, 160px)", lineHeight: 0.9, fontFamily: "'Playfair Display', serif", fontWeight: 700, color: "#C9184A", display: "block", marginBottom: "8px" }}>Women's</div>
          <div style={{ fontSize: "clamp(72px, 14vw, 160px)", lineHeight: 0.9, fontFamily: "'Playfair Display', serif", fontWeight: 700, marginBottom: "40px" }}>
            <div className="shimmer-text" style={{ display: "block" }}>Day</div>
          </div>
          <div style={{ width: "120px", height: "1px", background: "linear-gradient(90deg, transparent, #D4AF37, transparent)", margin: "0 auto 36px" }} />
          <p style={{ fontSize: "clamp(17px, 2.5vw, 24px)", lineHeight: 1.9, color: "#f5d0d8", maxWidth: "640px", margin: "0 auto 50px", fontStyle: "italic", fontWeight: 300 }}>
            To every woman who has shaped our world with her love, courage, and unyielding spirit — this is your moment.
          </p>
          <div style={{ fontSize: "72px" }} className="float-anim">🌺</div>
        </div>

        <div style={{ position: "absolute", bottom: "32px", left: "50%", transform: "translateX(-50%)", display: "flex", flexDirection: "column", alignItems: "center", gap: "8px", color: "rgba(212,175,55,0.5)", fontSize: "10px", letterSpacing: "4px", fontFamily: "Cinzel" }}>
          <span>SCROLL</span>
          <div style={{ width: "1px", height: "50px", background: "linear-gradient(to bottom, rgba(212,175,55,0.5), transparent)" }} />
        </div>
      </section>

      {/* ═══ UPLOAD SECTION ═══ */}
      <section style={{ background: "linear-gradient(180deg, #080005 0%, #160010 50%, #080005 100%)", padding: "100px 24px", position: "relative" }}>
        <div style={{ maxWidth: "1200px", margin: "0 auto" }}>
          <div style={{ textAlign: "center", marginBottom: "70px" }}>
            <p style={{ fontSize: "12px", letterSpacing: "7px", color: "#D4AF37", textTransform: "uppercase", marginBottom: "18px", fontFamily: "Cinzel" }}>✦ &nbsp; Her Story In Five Frames &nbsp; ✦</p>
            <h2 style={{ fontFamily: "'Playfair Display', serif", fontSize: "clamp(38px, 6vw, 70px)", fontWeight: 700, lineHeight: 1.15, color: "#fff", marginBottom: "24px" }}>
              Upload <span style={{ color: "#C9184A", fontStyle: "italic" }}>Mom's</span> Photos
            </h2>
            <p style={{ fontSize: "20px", color: "#f5d0d8", maxWidth: "580px", margin: "0 auto 20px", lineHeight: 1.9, fontWeight: 300 }}>
              Share 5 precious moments. Our AI will read the soul of each image and craft a personalized poetic tribute — just for her.
            </p>
            {uploadedCount > 0 && (
              <div style={{ display: "inline-flex", alignItems: "center", gap: "10px", background: "rgba(201,24,74,0.15)", border: "1px solid rgba(201,24,74,0.3)", borderRadius: "30px", padding: "8px 20px", marginTop: "10px" }}>
                <span style={{ fontSize: "18px" }}>🌸</span>
                <span style={{ fontSize: "14px", color: "#f5d0d8", letterSpacing: "2px", fontFamily: "Cinzel" }}>{uploadedCount} of 5 moments added</span>
              </div>
            )}
          </div>
          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(200px, 1fr))", gap: "24px", maxWidth: "1100px", margin: "0 auto" }}>
            {images.map((img, i) => <ImageSlot key={i} index={i} img={img} onUpload={handleUpload} />)}
          </div>
          <p style={{ textAlign: "center", marginTop: "32px", fontSize: "13px", color: "rgba(245,208,216,0.35)", letterSpacing: "2px", fontFamily: "Cinzel" }}>CLICK ANY FRAME TO ADD YOUR PHOTO</p>
        </div>
      </section>

      {/* ═══ MOM CAPABILITIES TRIBUTE ═══ */}
      <section style={{ background: "linear-gradient(135deg, #2a0018 0%, #1a000f 60%, #080005 100%)", padding: "110px 24px", position: "relative", overflow: "hidden" }}>
        <div style={{ position: "absolute", left: "-200px", top: "50%", transform: "translateY(-50%)", width: "600px", height: "600px", borderRadius: "50%", background: "radial-gradient(circle, rgba(201,24,74,0.08) 0%, transparent 70%)", pointerEvents: "none" }} />
        <div style={{ position: "absolute", right: "-150px", top: "20%", width: "400px", height: "400px", borderRadius: "50%", background: "radial-gradient(circle, rgba(212,175,55,0.05) 0%, transparent 70%)", pointerEvents: "none" }} />
        <div style={{ maxWidth: "1100px", margin: "0 auto", position: "relative", zIndex: 1 }}>
          <div style={{ textAlign: "center", marginBottom: "70px" }}>
            <div style={{ fontSize: "80px", marginBottom: "24px" }} className="float-anim">💝</div>
            <p style={{ fontSize: "12px", letterSpacing: "7px", color: "#D4AF37", textTransform: "uppercase", marginBottom: "18px", fontFamily: "Cinzel" }}>✦ &nbsp; Her Capabilities &nbsp; ✦</p>
            <h2 style={{ fontFamily: "'Playfair Display', serif", fontSize: "clamp(38px, 5.5vw, 68px)", fontWeight: 700, lineHeight: 1.2, color: "#fff", marginBottom: "20px" }}>
              The Woman Who <span style={{ color: "#C9184A", fontStyle: "italic" }}>Built Us</span>
            </h2>
            <p style={{ fontSize: "20px", color: "#f5d0d8", maxWidth: "600px", margin: "0 auto", lineHeight: 1.9, fontWeight: 300 }}>
              Behind every achievement, every smile, every milestone — she was there. Her capabilities are immeasurable.
            </p>
          </div>

          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(300px, 1fr))", gap: "24px", marginBottom: "70px" }}>
            {CAPABILITIES.map((c, i) => (
              <div key={i} className="capability-card" style={{ background: "rgba(255,255,255,0.04)", border: "1px solid rgba(212,175,55,0.12)", borderRadius: "20px", padding: "36px 28px", backdropFilter: "blur(10px)" }}>
                <div style={{ fontSize: "44px", marginBottom: "18px" }}>{c.icon}</div>
                <h3 style={{ fontFamily: "'Playfair Display', serif", fontSize: "22px", color: "#D4AF37", marginBottom: "14px", lineHeight: 1.3 }}>{c.title}</h3>
                <p style={{ fontSize: "16px", color: "#f5d0d8", lineHeight: 1.85, fontWeight: 300 }}>{c.desc}</p>
              </div>
            ))}
          </div>

          <div className="pulse-anim" style={{ background: "rgba(201,24,74,0.08)", border: "1px solid rgba(201,24,74,0.25)", borderRadius: "24px", padding: "60px 50px", textAlign: "center", position: "relative", overflow: "hidden" }}>
            <div style={{ position: "absolute", top: 0, left: 0, right: 0, height: "2px", background: "linear-gradient(90deg, transparent, #C9184A, #D4AF37, #C9184A, transparent)" }} />
            <div style={{ fontSize: "40px", marginBottom: "24px" }}>🌹</div>
            <blockquote style={{ fontFamily: "'Playfair Display', serif", fontSize: "clamp(20px, 3vw, 30px)", fontStyle: "italic", lineHeight: 1.8, color: "#fff", marginBottom: "24px", fontWeight: 400 }}>
              "She is the first chapter of your story, the ink that never runs dry, the love that never asks why — she is your mother, your miracle, your forever home."
            </blockquote>
            <div style={{ fontSize: "12px", color: "#D4AF37", letterSpacing: "5px", fontFamily: "Cinzel" }}>— WITH LOVE, ON WOMEN'S DAY 2026 —</div>
          </div>
        </div>
      </section>

      {/* ═══ GREAT INDIAN WOMEN CAROUSEL ═══ */}
      <section style={{ background: "linear-gradient(180deg, #080005 0%, #120010 50%, #080005 100%)", padding: "110px 24px", overflow: "hidden" }}>
        <div style={{ maxWidth: "1000px", margin: "0 auto" }}>
          <div style={{ textAlign: "center", marginBottom: "70px" }}>
            <p style={{ fontSize: "12px", letterSpacing: "7px", color: "#D4AF37", textTransform: "uppercase", marginBottom: "18px", fontFamily: "Cinzel" }}>✦ &nbsp; Legends of Bharat Mata &nbsp; ✦</p>
            <h2 style={{ fontFamily: "'Playfair Display', serif", fontSize: "clamp(38px, 5.5vw, 68px)", fontWeight: 700, color: "#fff", lineHeight: 1.2, marginBottom: "16px" }}>
              Great Women of <span style={{ color: "#C9184A" }}>India</span>
            </h2>
            <p style={{ fontSize: "19px", color: "#f5d0d8", maxWidth: "500px", margin: "0 auto", lineHeight: 1.9, fontWeight: 300 }}>Women who rewrote history and made a nation proud</p>
          </div>

          {/* Carousel Card */}
          <div key={carouselIdx} className="woman-card" style={{ background: "rgba(255,255,255,0.025)", border: "1px solid rgba(212,175,55,0.18)", borderRadius: "28px", overflow: "hidden", backdropFilter: "blur(16px)", marginBottom: "40px" }}>
            <div style={{ height: "3px", background: `linear-gradient(90deg, #C9184A, #D4AF37, ${cur.accent}, #D4AF37, #C9184A)`, backgroundSize: "200% auto", animation: "borderRotate 4s ease infinite" }} />
            <div style={{ display: "flex", flexWrap: "wrap" }}>
              {/* Image Column */}
              <div style={{ width: "100%", maxWidth: "380px", minHeight: "420px", position: "relative", overflow: "hidden", flexShrink: 0 }}>
                <div style={{ position: "absolute", inset: 0, background: `linear-gradient(135deg, ${cur.accent}88 0%, rgba(8,0,5,0.8) 100%)`, zIndex: 1 }} />
                <img src={cur.img} alt={cur.name} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "center top", display: "block", minHeight: "420px" }}
                  onError={e => { e.target.style.display = "none"; e.target.parentElement.style.background = `linear-gradient(135deg, ${cur.accent}, #1a000f)`; }} />
                <div style={{ position: "absolute", bottom: "24px", left: "24px", zIndex: 2 }}>
                  <div style={{ fontSize: "56px", filter: "drop-shadow(0 4px 12px rgba(0,0,0,0.5))" }}>{cur.emoji}</div>
                </div>
                <div style={{ position: "absolute", top: "20px", right: "20px", zIndex: 2, background: "rgba(0,0,0,0.5)", borderRadius: "30px", padding: "4px 14px", fontSize: "11px", color: "#D4AF37", letterSpacing: "2px", fontFamily: "Cinzel", backdropFilter: "blur(8px)" }}>
                  {`${carouselIdx + 1} / ${INDIAN_WOMEN.length}`}
                </div>
              </div>

              {/* Content Column */}
              <div style={{ flex: 1, minWidth: "280px", padding: "48px 44px", display: "flex", flexDirection: "column", justifyContent: "center" }}>
                <div style={{ fontSize: "11px", letterSpacing: "5px", color: "#D4AF37", textTransform: "uppercase", marginBottom: "14px", fontFamily: "Cinzel" }}>{cur.years}</div>
                <h3 style={{ fontFamily: "'Playfair Display', serif", fontSize: "clamp(30px, 4vw, 46px)", fontWeight: 700, color: "#fff", marginBottom: "8px", lineHeight: 1.15 }}>{cur.name}</h3>
                <div style={{ fontSize: "17px", color: "#C9184A", marginBottom: "16px", fontStyle: "italic" }}>{cur.title}</div>
                <div style={{ display: "inline-block", width: "fit-content", background: "rgba(212,175,55,0.1)", border: "1px solid rgba(212,175,55,0.25)", borderRadius: "20px", padding: "5px 16px", fontSize: "12px", color: "#D4AF37", marginBottom: "24px", letterSpacing: "1px", fontFamily: "Cinzel" }}>{cur.role}</div>
                <p style={{ fontSize: "16px", lineHeight: 1.9, color: "#f5d0d8", marginBottom: "28px", fontWeight: 300 }}>{cur.fact}</p>
                <div style={{ borderLeft: "3px solid #D4AF37", paddingLeft: "20px" }}>
                  <p style={{ fontFamily: "'Playfair Display', serif", fontSize: "17px", fontStyle: "italic", color: "#D4AF37", lineHeight: 1.8 }}>"{cur.quote}"</p>
                </div>
              </div>
            </div>
          </div>

          {/* Navigation */}
          <div style={{ display: "flex", alignItems: "center", justifyContent: "center", gap: "20px", flexWrap: "wrap" }}>
            <button className="nav-btn" onClick={() => navigate(-1)} style={{ width: "52px", height: "52px", borderRadius: "50%", border: "1px solid rgba(212,175,55,0.35)", background: "rgba(255,255,255,0.05)", color: "#D4AF37", fontSize: "22px", cursor: "pointer", display: "flex", alignItems: "center", justifyContent: "center" }}>←</button>
            <div style={{ display: "flex", gap: "8px", flexWrap: "wrap", justifyContent: "center" }}>
              {INDIAN_WOMEN.map((_, i) => (
                <button key={i} className="carousel-dot" onClick={() => { clearInterval(autoRef.current); setCarouselIdx(i); }} style={{ width: i === carouselIdx ? "28px" : "8px", height: "8px", borderRadius: "4px", background: i === carouselIdx ? "#C9184A" : "rgba(212,175,55,0.25)" }} />
              ))}
            </div>
            <button className="nav-btn" onClick={() => navigate(1)} style={{ width: "52px", height: "52px", borderRadius: "50%", border: "1px solid rgba(212,175,55,0.35)", background: "rgba(255,255,255,0.05)", color: "#D4AF37", fontSize: "22px", cursor: "pointer", display: "flex", alignItems: "center", justifyContent: "center" }}>→</button>
          </div>
        </div>
      </section>

      {/* ═══ FOOTER ═══ */}
      <footer style={{ background: "#040002", padding: "80px 24px 60px", textAlign: "center", borderTop: "1px solid rgba(212,175,55,0.08)", position: "relative", overflow: "hidden" }}>
        <div style={{ position: "absolute", top: 0, left: 0, right: 0, height: "1px", background: "linear-gradient(90deg, transparent, #D4AF37, #C9184A, #D4AF37, transparent)" }} />
        <div style={{ fontSize: "64px", marginBottom: "24px" }} className="float-anim">🌸</div>
        <h3 style={{ fontFamily: "'Playfair Display', serif", fontSize: "34px", color: "#D4AF37", marginBottom: "18px" }}>Happy Women's Day</h3>
        <p style={{ fontSize: "18px", color: "#f5d0d8", maxWidth: "520px", margin: "0 auto 36px", lineHeight: 1.9, fontStyle: "italic", fontWeight: 300 }}>Every day is a celebration of the extraordinary women who make our world more beautiful, more brave, more whole.</p>
        <div style={{ display: "flex", justifyContent: "center", gap: "16px", fontSize: "28px", marginBottom: "36px" }}>
          {["🌹", "💝", "🌺", "✨", "🌸"].map((e, i) => <span key={i} style={{ animation: `float ${3 + i * 0.4}s ease-in-out ${i * 0.3}s infinite` }}>{e}</span>)}
        </div>
        <div style={{ width: "80px", height: "1px", background: "linear-gradient(90deg, transparent, #D4AF37, transparent)", margin: "0 auto 24px" }} />
        <p style={{ fontSize: "11px", color: "rgba(245,208,216,0.3)", letterSpacing: "4px", fontFamily: "Cinzel" }}>MADE WITH ❤️ FOR EVERY WOMAN WHO MATTERS</p>
      </footer>
    </div>
  );
}
