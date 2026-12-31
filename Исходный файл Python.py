import os
import webbrowser

HTML = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>С Новым Годом! 🎄</title>
<style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body {
        height: 100vh;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        background: radial-gradient(circle at 50% 30%, #1b2a4a 0%, #060b18 100%);
        overflow: hidden;
        font-family: 'Segoe UI', sans-serif;
        text-align: center;
        padding: 0 20px;
    }

    /* Снежинки */
    .snowflake {
        position: absolute;
        top: -30px;
        color: #fff;
        pointer-events: none;
        animation: fall linear infinite;
        opacity: 0.8;
    }

    @keyframes fall {
        0%   { transform: translateY(-30px) rotate(0deg); opacity: 0; }
        10%  { opacity: 0.9; }
        100% { transform: translateY(105vh) rotate(360deg); opacity: 0.9; }
    }

    /* Ёлка */
    .tree {
        position: relative;
        width: 0;
        height: 0;
        margin-bottom: 10px;
        animation: sway 3s ease-in-out infinite;
        transform-origin: bottom center;
    }
    .tree div {
        position: absolute;
        left: 50%;
        transform: translateX(-50%);
        width: 0;
        height: 0;
        border-left: 60px solid transparent;
        border-right: 60px solid transparent;
        border-bottom: 90px solid #1e8e3e;
        filter: drop-shadow(0 0 8px #1e8e3e);
    }
    .tree .t1 { top: 0;   border-left-width: 45px; border-right-width: 45px; border-bottom-width: 70px; }
    .tree .t2 { top: 55px; border-left-width: 60px; border-right-width: 60px; border-bottom-width: 85px; }
    .tree .t3 { top: 120px; border-left-width: 75px; border-right-width: 75px; border-bottom-width: 100px; }

    .trunk {
        width: 18px;
        height: 30px;
        background: #6b3e1f;
        margin: 0 auto;
        border-radius: 3px;
    }

    .star {
        position: absolute;
        top: -30px;
        left: 50%;
        transform: translateX(-50%);
        font-size: 28px;
        color: #ffd700;
        text-shadow: 0 0 15px #ffd700, 0 0 30px #ffd700;
        animation: twinkle 1.5s infinite alternate;
        z-index: 2;
    }

    @keyframes twinkle {
        from { opacity: 0.6; transform: translateX(-50%) scale(0.9); }
        to   { opacity: 1;   transform: translateX(-50%) scale(1.15); }
    }

    @keyframes sway {
        0%, 100% { transform: rotate(-2deg); }
        50%      { transform: rotate(2deg); }
    }

    /* Текст */
    .title {
        font-size: 2.6rem;
        font-weight: 800;
        letter-spacing: 2px;
        color: #fff;
        text-shadow: 0 0 20px #00c2ff, 0 0 40px #00c2ff;
        opacity: 0;
        animation: fadeUp 1.5s 0.3s forwards;
        margin-top: 10px;
    }

    .subtitle {
        font-size: 1.2rem;
        color: #d7e6ff;
        margin-top: 18px;
        line-height: 1.6;
        max-width: 600px;
        opacity: 0;
        animation: fadeUp 1.5s 1.2s forwards;
        text-shadow: 0 0 10px rgba(0,194,255,0.5);
    }

    .thanks {
        margin-top: 22px;
        font-size: 1.05rem;
        color: #ffd9e6;
        opacity: 0;
        animation: fadeUp 1.5s 2s forwards;
        text-shadow: 0 0 10px #ff2d55;
    }

    @keyframes fadeUp {
        from { opacity: 0; transform: translateY(25px); }
        to   { opacity: 1; transform: translateY(0); }
    }
</style>
</head>
<body>

    <div class="tree">
        <div class="star">★</div>
        <div class="t1"></div>
        <div class="t2"></div>
        <div class="t3"></div>
    </div>
    <div class="trunk"></div>

    <div class="title">С Новым Годом!</div>

    <div class="subtitle">
        Пусть новый год принесёт счастье, здоровье и исполнение всех желаний 🎁
    </div>

    <div class="thanks">Спасибо за всё, что ты делаешь 💛</div>

    <script>
        // Снег
        const snowChars = ['❄', '❅', '❆', '•'];
        setInterval(() => {
            const s = document.createElement('div');
            s.className = 'snowflake';
            s.textContent = snowChars[Math.floor(Math.random() * snowChars.length)];
            s.style.left = Math.random() * 100 + 'vw';
            s.style.fontSize = (8 + Math.random() * 18) + 'px';
            s.style.animationDuration = (5 + Math.random() * 6) + 's';
            document.body.appendChild(s);
            setTimeout(() => s.remove(), 12000);
        }, 200);
    </script>
</body>
</html>
"""

def main():
    filename = os.path.join(os.path.dirname(os.path.abspath(__file__)), "newyear.html")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(HTML)
    print(f"Открытка создана: {filename}")
    webbrowser.open("file://" + filename.replace("\\", "/"))

if __name__ == "__main__":
    main()