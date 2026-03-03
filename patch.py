from pathlib import Path
p=Path('/mnt/data/v24/index.html')
text=p.read_text(encoding='utf-8')

# Global anti-select
text=text.replace('body{', 'body{\n  -webkit-tap-highlight-color: transparent;\n  -webkit-touch-callout: none;\n  -webkit-user-select: none;\n  user-select: none;\n')
if 'input,textarea{' not in text:
    text=text.replace('button{', 'input,textarea{ -webkit-user-select:text; user-select:text; }\nbutton{')

# Center padding
text=text.replace(
""".center{\n      min-height: 100vh;\n      display:flex;\n      flex-direction:column;\n      justify-content:center;\n      align-items:center;\n      padding: 36px 18px 18px;\n      gap: 12px;\n    }""",
""".center{\n      min-height: 100vh;\n      display:flex;\n      flex-direction:column;\n      justify-content:center;\n      align-items:center;\n      padding: 28px 18px calc(72px + env(safe-area-inset-bottom, 0px));\n      gap: 12px;\n    }"""
)

# Actions padding
text=text.replace(
""".actions{\n      width: min(420px, 92vw);\n      margin-top: 14px;\n      display:flex;\n      flex-direction:column;\n      gap: 10px;\n      align-items:center;\n    }""",
""".actions{\n      width: min(420px, 92vw);\n      margin-top: 14px;\n      display:flex;\n      flex-direction:column;\n      gap: 10px;\n      align-items:center;\n      padding-bottom: calc(64px + env(safe-area-inset-bottom, 0px));\n    }"""
)

# Tabs CSS block replace: locate existing block substring
old_tabs_css = """.tabs{\n      display:flex;\n      gap: 10px;\n      margin-top: 14px;\n      width: min(420px, 92vw);\n    }\n    .tab{\n      flex:1;\n      text-align:center;\n      padding: 12px 0;\n      border-radius: 999px;\n      border: 1px solid rgba(255,255,255,0.12);\n      background: rgba(255,255,255,0.06);\n      color: rgba(255,255,255,0.82);\n      font-weight: 800;\n      letter-spacing: -0.02em;\n      cursor:pointer;\n    }\n    .tab.active{\n      background: rgba(255,255,255,0.92);\n      color:#0b0b0b;\n    }"""
new_tabs_css = """.tabs{\n      display:flex;\n      gap: 10px;\n      margin-top: 14px;\n      width: min(420px, 92vw);\n      justify-content:center;\n    }\n    .tab{\n      flex: 1;\n      text-align:center;\n      padding: 10px 0;\n      border-radius: 999px;\n      border: 1px solid rgba(255,255,255,0.16);\n      background: rgba(255,255,255,0.06);\n      color: rgba(255,255,255,0.85);\n      font-weight: 800;\n      letter-spacing: -0.01em;\n      cursor:pointer;\n      transition: transform .12s ease, background .18s ease, border-color .18s ease;\n    }\n    .tab:active{ transform: scale(0.98); }\n    .tab.active{\n      border-color: rgba(255,255,255,0.22);\n      box-shadow: 0 10px 28px rgba(0,0,0,0.45);\n      color: #0b0b0b;\n    }\n    .tab[data-mode='friends'].active{ background: linear-gradient(135deg, rgba(80,140,255,0.95), rgba(120,190,255,0.95)); }\n    .tab[data-mode='crush'].active{ background: linear-gradient(135deg, rgba(255,90,170,0.95), rgba(255,155,210,0.95)); }\n    .tab[data-mode='chaos'].active{ background: linear-gradient(135deg, rgba(255,145,60,0.95), rgba(255,210,120,0.95)); }"""
if old_tabs_css in text:
    text=text.replace(old_tabs_css,new_tabs_css)

# Daily screen buttons
text=text.replace(
"""<div class=\"btnRow\">\n        <button class=\"btn primary\" id=\"btn_daily_done\">done</button>\n      </div>""",
"""<div class=\"btnRow\" style=\"gap:12px\">\n        <button class=\"btn primary\" id=\"btn_daily_send\">send one vibe</button>\n        <button class=\"btn secondary\" id=\"btn_daily_done\">done</button>\n      </div>"""
)

# Icebreakers list
old_ice = """const ICEBREAKERS = [\n      'be honest... did they get it right? 😅',\n      'plot twist: what vibe do *i* give? 👀',\n      'ok but... friends, crush, or chaos?',\n      'why did you guess that? 😭',\n      'if this is crush mode just say it 💖'\n    ];"""
new_ice = """const ICEBREAKERS = [\n      'lowkey… did you get my vibe right? 😭',\n      'ok be real: friends, crush, or chaos? 👀',\n      'what vibe does this give rn? (1 word) ✨',\n      'why did you pick that vibe?? 🫠',\n      'rate the guess 1–10 💀',\n      'drop a vibe for me back 😮‍💨'\n    ];"""
if old_ice in text:
    text=text.replace(old_ice,new_ice)

# Selfie capture: mark seen
text=text.replace(
"""localStorage.setItem(KEY_SELFIE,data);\n        closeModal();\n        toast('saved');\n        renderResult();""",
"""localStorage.setItem(KEY_SELFIE,data);\n        localStorage.setItem(KEY_SELFIE_SEEN,'1');\n        closeModal();\n        toast('saved');\n        renderResult();"""
)

# Selfie share prompt handler (m_share)
old_m_share = """$('m_share').onclick = async () => {\n      const txt = `what vibe does this give? 👀\n\noptions: calm · romantic · chaotic · confident\n\ntry: ${location.href.split('#')[0]}`;\n      try{ await navigator.clipboard.writeText(txt); toast('prompt copied'); }catch(e){ toast('copy failed'); }\n    };"""
new_m_share = """$('m_share').onclick = async () => {\n      const txt = `what vibe does this give? 👀\n\noptions: calm · romantic · chaotic · confident\n\ntry: ${location.href.split('#')[0]}`;\n      const dataUrl = storage.getItem(keySelfie);\n      try{\n        if(navigator.share){\n          if(dataUrl){\n            const res = await fetch(dataUrl);\n            const blob = await res.blob();\n            const file = new File([blob], 'selfie-vibe.jpg', {type: blob.type || 'image/jpeg'});\n            await navigator.share({ text: txt, files:[file] });\n            toast('shared');\n            return;\n          }\n          await navigator.share({ text: txt });\n          toast('shared');\n          return;\n        }\n      }catch(e){}\n      try{ await navigator.clipboard.writeText(txt); toast('prompt copied'); }catch(e){ toast('copy failed'); }\n    };"""
if old_m_share in text:
    text=text.replace(old_m_share,new_m_share)

# Share link handler (btn_shareLink)
old_link = """btn_shareLink.onclick = async ()=>{\n      const url = location.href.split('#')[0];\n      copyText(url);\n      toast('link copied');\n    };"""
new_link = """btn_shareLink.onclick = async ()=>{\n      const url = location.href.split('#')[0];\n      try{\n        if(navigator.share){\n          await navigator.share({ url, text: 'guess my vibe 👀' });\n          toast('shared');\n          return;\n        }\n      }catch(e){}\n      copyText(url);\n      toast('link copied');\n    };"""
if old_link in text:
    text=text.replace(old_link,new_link)

# Reaction share upgrade
old_react = """copyText(msg);\n      toast('reaction copied');\n      bumpGIF();\n    };"""
new_react = """try{\n        if(navigator.share){\n          await navigator.share({ text: msg });\n          toast('sent');\n          bumpGIF();\n          return;\n        }\n      }catch(e){}\n      copyText(msg);\n      toast('reaction copied');\n      bumpGIF();\n    };"""
if old_react in text:
    text=text.replace(old_react,new_react)

# Nudge intro down a touch
if '#scr_intro .eyes' not in text:
    text=text.replace(
""".eyes{\n      font-size: 36px;\n      filter: drop-shadow(0 10px 18px rgba(0,0,0,0.6));\n      margin-bottom: 4px;\n    }""",
""".eyes{\n      font-size: 36px;\n      filter: drop-shadow(0 10px 18px rgba(0,0,0,0.6));\n      margin-bottom: 4px;\n    }\n    #scr_intro .eyes{ margin-top: 10px; }"""
    )

# Wire daily send button in JS: we'll insert handler near btn_daily_done
needle = "btn_daily_done.onclick = ()=>show('intro');"
if needle in text and "btn_daily_send" not in text:
    text=text.replace(needle, "btn_daily_send.onclick = ()=>{ show('guess'); };\n    " + needle)

p.write_text(text,encoding='utf-8')
print('patched ok')
