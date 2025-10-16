import time
import random

def show_intro():
    print("\n" + "="*50)
    print("🌌  🏰  🐉   ДОБРО ПОЖАЛОВАТЬ В ПЕЩЕРУ СУДЬБЫ!   🐉  🏰  🌌")
    print("="*50)
    print("Ты проснулся в темной пещере... Кто ты? Зачем здесь?")
    print("Перед тобой — выбор, от которого зависит твоя судьба...")
    print("="*50 + "\n")
    time.sleep(1)

def loading_animation():
    print("Загрузка мира", end="")
    for _ in range(3):
        time.sleep(0.7)
        print("🐉 🎮", end="", flush=True)
    print(" Готово! 🌟\n")
    time.sleep(0.5)

# Главное меню
def main_menu():
    while True:
        print("\n📜 Главное меню:")
        choice = input("1) Начать игру 🎮\n2) Выйти 💤\nВаш выбор: ").strip()
        if choice == "1":
            start_game()
        elif choice == "2":
            print("\nДо новых приключений! 👋")
            break
        else:
            print("❌ Неверный ввод. Попробуй снова.")

# 🎮 Основная игра
def start_game():
    hp = 5
    gold_play = 100

    print("\nТы просыпаешься в темной комнате. Перед тобой — две двери:")
    print("🚪 Левая дверь | 🚪 Правая дверь")
    time.sleep(1)

    user = input("\nКакую выберешь? (лево / право): ").strip().lower()

    if user in ["лево", "налево", "левая"]:
        hp, gold_play = left_door(hp, gold_play)
    elif user in ["право", "направо", "правая"]:
        hp, gold_play = right_door(hp, gold_play)
    else:
        print("❓ Ты сбился с пути... и вернулся к началу.")
        time.sleep(1)
        return

    final(hp, gold_play)

# 🚪 Левая дверь
def left_door(hp, gold_play):
    print("\nТы открываешь левую дверь и видишь сундук с сокровищами 💰📦")
    sunduk_opened = False
    in_chest_room = True

    while in_chest_room:
        action = input("\nЧто сделаешь? (открыть / осмотреть / уйти): ").strip().lower()

        if action == "открыть":
            if sunduk_opened:
                print("📦 Сундук уже открыт! Больше ничего нет.")
                continue

            sunduk_opened = True
            print("Ты открываешь сундук... 💫")
            time.sleep(1.5)

            if random.choice(["золото", "ловушка"]) == "золото":
                print("✨ Удача на твоей стороне! Ты находишь золото!")
                gold_play += 2
                print(f"💰 Золото: {gold_play}")
            else:
                print("⚠️ Ловушка! Острый шип впивается в руку!")
                hp -= 1
                print(f"❤️ Здоровье: {hp}")
                if hp <= 0:
                    return hp, gold_play

        elif action == "осмотреть":
            print("Ты осматриваешь комнату... Замечаешь два факела.")
            fakel = input("Какой выберешь? (выделяется / обычный): ").strip().lower()

            if fakel == "выделяется":
                if random.choice(["проход", "ловушка"]) == "проход":
                    print("🪨 Стена дрожит... Открывается тайный проход!")
                    time.sleep(1)
                    print("Ты входишь в потайную комнату... 🕳️")
                    hp, gold_play = secret_door(hp, gold_play)
                    in_chest_room = False
                else:
                    print("🏹 Из стены вылетают стрелы! Ты ранен!")
                    hp -= 1
                    print(f"❤️ Здоровье: {hp}")
                    if hp <= 0:
                        return hp, gold_play
            else:
                print("🔥 Ты дергаешь обычный факел... Обжигаешь руку! Ничего не происходит.")

        elif action == "уйти":
            print("Ты покидаешь комнату и возвращаешься в коридор...")
            break
        else:
            print("❓ Не понял. Попробуй: открыть / осмотреть / уйти")

    return hp, gold_play

# 🕳️ Секретная комната
def secret_door(hp, gold_play):
    print("\nТы входишь в тёмное подземелье...")
    print("✨ На полу блестит монета! +1 золото.")
    gold_play += 1

    print("\nВнезапно — огромная крыса! 🐀 Она бросается на тебя!")
    battle = input("Что сделаешь? (увернуться / атаковать): ").strip().lower()

    if battle == "увернуться":
        print("\n✅ Ты ловко уворачиваешься! Крыса врезается в стену и убегает.")
        print("\nВ углу ты видишь странного человека... Это торговец жизнями! ❤️‍🔥")
        print(f"\n💰 У тебя: {gold_play} золота | ❤️ Здоровье: {hp}")
        print("Цены: 1 сердце = 2 золота | 2 сердца = 3 золота (скидка!)")

        buy = input("\nЧто купишь? (1 / 2 / ничего): ").strip()

        if buy == "1":
            if gold_play >= 2:
                gold_play -= 2
                hp += 1
                print("❤️ Ты восстановил 1 здоровье!")
            else:
                print("❌ Недостаточно золота! Нужно 2 монеты.")
        elif buy == "2":
            if gold_play >= 3:
                gold_play -= 3
                hp += 2
                print("❤️❤️ Ты восстановил 2 здоровья!")
            else:
                print("❌ Недостаточно золота! Нужно 3 монеты.")
        else:
            print("Ты решаешь не тратить золото.")

    elif battle == "атаковать":
        print("\n💥 Ты атакуешь... но крыса слишком быстра! Ты отлетаешь к стене!")
        hp -= 1
        if hp <= 0:
            print("💀 Ты падаешь без сил...")
            return hp, gold_play
    else:
        print("\n❓ Ты замешкался... Крыса кусает тебя!")
        hp -= 1
        if hp <= 0:
            return hp, gold_play

    return hp, gold_play

# 🚪 Правая дверь
def right_door(hp, gold_play):
    print("\n" + "🪨" * 40)
    print("Ты заходишь в правую дверь... Воздух звенит от тишины.")
    print("На стене начертана древняя загадка 🧩:")
    print('\n"Что с земли легко поднять, но трудно далеко кинуть?"\n')
    print("🪨" * 40)
    
    answer = input("Твой ответ: ").strip().lower()

    if answer == "пух":
        print("\n✨ *Звонкий щелчок!* Стена расступается...")
        print("✅ Ты угадал! Из ниши выкатывается сундучок с золотом!")
        gold_play += 2
        print(f"💰 Золото: {gold_play}")
        
        time.sleep(1)
        print("\nТы оглядываешься... В углу мерцают странные руны 🔮")
        print("Любопытство берёт верх — ты подходишь и касаешься одной из них...")
        
        time.sleep(1.5)
        print("\n💥 БА-БАХ!!! Земля дрожит! Стены трещат!")
        print("Из тьмы выходит... 🐉 МОНСТР НЕВИДАННЫХ РАЗМЕРОВ! 🐉")
        print("Он огромен... но движется медленно.")

        # Проверка: достаточно ли сил и золота, чтобы сражаться?
        if gold_play >= 3 and hp >= 2:
            print("\n🔥 Ты чувствуешь: это твой шанс на славу!")
            print("❤️ Здоровье:", hp, "| 💰 Золото:", gold_play)
            
            battle = input("\nЧто сделаешь?\n1) Атаковать в лоб! ⚔️\n2) Бросить золото как приманку (–2 золота) 🪙\nВыбор: ").strip()

            if battle == "1":
                print("\nТы бросаешься в атаку с криком!")
                time.sleep(1)
                if random.choice([True, False]):
                    print("🎯 УДАЧНЫЙ УДАР! Монстр рухнул, рассыпавшись в пыль!")
                    print("Из его останков выпадает клад!")
                    gold_play += 3
                    print(f"✨ Твоё золото теперь: {gold_play} 💰")
                else:
                    print("❌ Монстр парирует твой удар и наносит сокрушительный ответный!")
                    hp = 0
                    print("💀 Ты падаешь... Свет гаснет...")
                    return hp, gold_play

            elif battle == "2":
                if gold_play >= 2:
                    print("\nТы швыряешь монеты в сторону — *звенит золото*!")
                    print("Монстр, заворожённый блеском, бросается за ними!")
                    gold_play -= 2
                    time.sleep(1)
                    print("Ты наносишь точный удар в спину!")
                    print("🐉 Монстр издаёт последний рёв... и исчезает.")
                    print(f"💰 Осталось золота: {gold_play}")
                else:
                    print("\nТы тянешься за золотом... но карманы пусты!")
                    print("Монстр замечает твою заминку и атакует!")
                    hp -= 2
                    if hp <= 0:
                        print("💀 Ты не выдержал удара...")
                        return hp, gold_play
            else:
                print("\nТы колеблешься... Монстр не ждёт!")
                hp = 0
                print("💀 Его лапа сметает тебя в мгновение ока...")
                return hp, gold_play

        else:
            print("\nТы смотришь на чудовище... и понимаешь: сейчас не время для героизма.")
            print("Сердце стучит, как барабан... Ты разворачиваешься и бежишь!")
            print("💨 Ты еле успеваешь выскочить обратно в коридор...")
            time.sleep(1)

    else:
        print("\n❌ Загадка осталась неразгаданной...")
        print("Под твоими ногами — внезапный провал! ⚠️")
        hp -= 1
        print(f"❤️ Здоровье: {hp}")
        if hp <= 0:
            print("💀 Ты падаешь в бездну... и теряешь сознание...")
            return hp, gold_play

    return hp, gold_play

# 🏁 Финал игры
def final(hp, gold_play):
    print("\n" + "="*50)
    print("🏁 КОНЕЦ ПРИКЛЮЧЕНИЯ")
    print("="*50)

    if hp <= 0:
        print("💀 Ты не выжил... Но твоя легенда останется.")
    elif gold_play > 7:
        print("🏆 Ты не только выжил — ты разбогател! Победа!")
    elif gold_play > 0:
        print("✨ Ты выжил и нашёл немного золота. Отличный результат!")
    else:
        print("👣 Ты выжил... но ушёл с пустыми руками. В следующий раз повезёт!")

    print(f"\n❤️ Здоровье: {max(hp, 0)} | 💰 Золото: {gold_play}")
    print("="*50)

#Запуск игры
if __name__ == "__main__":
    show_intro()
    loading_animation()
    main_menu()
