import time

def solve(n, jobs):
    jobs.sort(key=lambda x: x[1])
    memo = {}
    def backtrack(idx):
        if idx < 0: return 0
        if idx in memo: return memo[idx]
        res_exclude = backtrack(idx - 1)
        last_idx = -1
        for j in range(idx - 1, -1, -1):
            if jobs[j][1] <= jobs[idx][0]:
                last_idx = j
                break
        res_include = jobs[idx][2] + backtrack(last_idx)
        memo[idx] = max(res_include, res_exclude)
        return memo[idx]
    return backtrack(n - 1)

def start_app():
    print("🌟 Xush kelibsiz! Men sizning vaqtingizni va foydangizni hisoblovchi yordamchingizman. 🌟")
    name = input("Ismingiz nima? 😊 -> ")
    
    print(f"\nSalom, {name}! Keling, rejalaringizni ko'rib chiqamiz... ✨")
    
    try:
        n = int(input("Bugun nechta ishni rejalashtirdingiz? (son kiriting) -> "))
        
        if n <= 0:
            print(f"Iye, {name}, bugun dam olmoqchimisiz? 😴 Mayli, dam olish ham kerak!")
            return

        user_data = []
        print(f"\nJudayam yaxshi! Endi ishlarning vaqti va foydasini kiriting 👇")
        print("(Masalan: 1 4 10 — ya'ni 1-soatdan 4-soatgacha ish va 10$ foyda)")
        
        for i in range(n):
            data = input(f"{i+1}-ish ma'lumotlari: ")
            user_data.append(tuple(map(int, data.split())))

        print("\n🔄 Hisob-kitob qilinmoqda...")
        time.sleep(1.5) # Biroz kutish effekti

        result = solve(n, user_data)

        print("\n" + "="*40)
        if result > 50:
            print(f"🚀 Zo'r natija, {name}! Siz bugun {result} foyda olishingiz mumkin! 🤑")
        elif result > 0:
            print(f"✅ Yaxshi, {name}. Sizning maksimal foydangiz: {result} ni tashkil qiladi. 👍")
        else:
            print(f"🧐 {name}, hisob-kitobga ko'ra foyda ko'rinmadi. Rejalarni qayta ko'rib chiqing.")
        print("="*40)

    except ValueError:
        print(f"\n❌ Voy, {name}! Faqat son kiritishingiz kerak edi. Qaytadan urinib ko'ring! 🔄")

# Dasturni ishga tushirish
start_app()
