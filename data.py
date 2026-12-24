"""Small hand-made movie catalogue: title | genres | short keywords. Add more rows to improve results."""

MOVIES = """
Interstellar|scifi drama space|astronaut wormhole time family survival planet
The Martian|scifi adventure space|astronaut mars survival science rescue
Gravity|scifi thriller space|astronaut orbit survival disaster
Inception|scifi thriller action|dream heist mind subconscious layers
The Matrix|scifi action|simulation hacker reality rebellion machines
Blade Runner 2049|scifi drama noir|android identity future detective
Arrival|scifi drama mystery|alien language time linguist
3 Idiots|comedy drama|college engineering friendship pressure dreams
Chhichhore|comedy drama|college engineering friendship hostel failure
Zindagi Na Milegi Dobara|comedy drama adventure|friendship road trip travel self discovery
Dil Chahta Hai|comedy drama romance|friendship youth love travel
Taare Zameen Par|drama family|child school dyslexia teacher
Dangal|drama sport biography|wrestling father daughters training victory
Chak De India|drama sport|hockey coach team women victory
Lagaan|drama sport history|cricket village colonial team victory
Swades|drama|engineer village india return science
Andhadhun|thriller crime comedy|pianist murder mystery twist
Drishyam|thriller crime drama|family murder cover up police mystery
Kahaani|thriller mystery|missing husband pregnant woman twist
The Dark Knight|action crime thriller|hero villain city chaos
Mad Max Fury Road|action adventure|desert chase rebellion survival
Toy Story|animation family comedy|toys friendship adventure
Up|animation family adventure|old man balloons travel friendship
Spirited Away|animation fantasy family|girl spirit world magic courage
The Conjuring|horror thriller|haunted house family ghost investigators
The Shawshank Redemption|drama crime|prison friendship hope escape
Forrest Gump|drama romance comedy|life journey love history
Good Will Hunting|drama|genius mathematics therapy friendship
The Pursuit of Happyness|drama biography|father son struggle career success
Dead Poets Society|drama|school teacher poetry friendship dreams
Whiplash|drama music|drummer teacher ambition pressure
La La Land|romance drama music|dreams love jazz career
Titanic|romance drama history|ship love disaster survival
The Notebook|romance drama|love memory youth family
Jab We Met|romance comedy|road trip love travel self discovery
Yeh Jawaani Hai Deewani|romance comedy drama|friendship travel youth love career
Queen|comedy drama|woman solo travel self discovery
Hera Pheri|comedy crime|money friends confusion kidnapping
Munna Bhai MBBS|comedy drama|college medical kindness friendship
PK|comedy drama scifi|alien religion society truth
Dear Zindagi|drama romance|therapy career relationships self discovery
12th Fail|drama biography|exam struggle student dreams perseverance
Super 30|drama biography|teacher students exam mathematics poverty
Bhaag Milkha Bhaag|drama sport biography|runner training athlete victory
M.S. Dhoni: The Untold Story|drama sport biography|cricket captain dreams victory
Rocky|drama sport|boxer training underdog victory
The Social Network|drama biography|college startup friendship betrayal
A Beautiful Mind|drama biography|mathematics genius mind university
Ex Machina|scifi thriller|android artificial intelligence identity
The Prestige|thriller mystery drama|magician rivalry twist obsession
Shutter Island|thriller mystery|detective island mind twist
Gone Girl|thriller mystery crime|missing wife marriage twist
Se7en|thriller crime mystery|detective serial murder city
Parasite|thriller drama comedy|family class deception twist
Gladiator|action drama history|warrior revenge empire arena
Avengers: Endgame|action adventure scifi|hero team time villain
Spider-Man: Into the Spider-Verse|animation action adventure|hero teenager multiverse family
Inside Out|animation family comedy|emotions child mind friendship
Coco|animation family fantasy|music family memory spirit
WALL-E|animation scifi family|robot space love planet
Harry Potter and the Sorcerer's Stone|fantasy adventure family|magic school friendship orphan
The Lord of the Rings: The Fellowship of the Ring|fantasy adventure|quest journey ring friendship
A Quiet Place|horror thriller|family survival monsters silence
Get Out|horror thriller mystery|family secret deception mind
Tumbbad|horror fantasy|greed treasure curse family
Stree|horror comedy|ghost town friends mystery
"""

def parse(raw):
    return [dict(zip(("title", "genres", "keywords"), line.split("|"))) for line in raw.strip().splitlines()]
