import mangakatana

results = mangakatana.search(title="One Piece")

Target = 1169
first = results[0]
chapters = first.chapter_list()

chapter_numbers = [c.chapter for c in chapters]


def check():
   if Target in chapter_numbers:
    print("Out")
   
   else :
     print("Not out") 


check()
