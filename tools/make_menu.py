import json, sys
def sec(name, rows, note=None):
    s = {"name": name, "items": []}
    if note: s["note"] = note
    for i, r in enumerate(rows):
        n, d, p = (r + ("",))[:3] if len(r) == 2 else r
        if len(r) == 2: n, p, d = r[0], r[1], ""
        s["items"].append({"id": f"{name[:3].lower()}{i}", "name": n, "description": d, "price": p})
    return s
C = []
C.append(sec("Predjela", [
 ("1. Gyoza svinjetina (5 kom)","svinjetina i povrće sa žara",6.0),
 ("2. Gyoza piletina (5 kom)","piletina, kupus, luk, đumbir, češnjak",6.0),
 ("3. Pohana gyoza (5 kom)","piletina, kupus, luk, đumbir, češnjak",6.0),
 ("4. Gyoza s povrćem (5 kom)","miješano povrće u tijestu od špinata",4.5),
 ("5. Shao mai (5 kom)","ravioli s kozicama i svinjetinom",6.5),
 ("6. Har gao shrimp (5 kom)","ravioli s kozicama i svinjetinom",7.0),
 ("7. Dim sum (3 kom)","svinjetina i povrće",5.5),
 ("8. Xiao long bao (4 kom)","svinjetina i povrće",5.5),
 ("9. Takoyaki (5 kom)","pečena kuglica od lignje",6.0),
 ("10. Karaage","panirana pržena piletina",7.0),
 ("11. Pileći štapići","piletina u panko mrvicama",7.0),
 ("12. Pileći ražnjići","piletina, jaja, celer, sezam",6.0),
 ("13. Pileća krilca","pileća krilca, brašno, sol, češnjak, paprika i biljno ulje",5.5),
 ("14. Pohana piletina s medom","pohana piletina, med, sezam",7.5),
 ("15. Ebi tempura (3 kom)","kozica u panko mrvicama",7.5),
 ("16. Pohani rakovi (4 kom)","rak u panko mrvicama",5.0),
 ("17. Pohani kruh (3 kom)","kruh, jaja, mlijeko, sol, ulje",3.0),
 ("18. Čips od jastoga","tapioka škrob, kozice, šećer, sol, biljno ulje",3.3),
 ("19. Spring rolls (3 kom)","mrkva, kupus, luk, shiitake gljive",5.0),
 ("20. Pohani luk (6 kom)","luk, brašno, sol, papar, ulje",4.0)]))
C.append(sec("Salata", [
 ("21. Edamame","sojine mahune",4.0),
 ("22. Goma wakame","salata od morskih algi, sezam",4.5),
 ("23. Salata hobotnica","hobotnica, rikula, limun, paprika, maslina",7.5),
 ("24. Salata kozice","kozice, rikula, limun, paprika, maslina",7.0),
 ("25. Salata od lososa","losos, salata, kukuruz, limun, rajčice, goma wakame, krastavci, nori alge, rakovica, sezam, mrkva, tabiko, maslinovo ulje, avokado, soja",8.5),
 ("26. Salata od tune","tuna, salata, kukuruz, limun, rajčice, goma wakame, krastavci, nori alge, rakovica, sezam, mrkva, tabiko, maslinovo ulje, avokado, soja",8.5),
 ("27. Salata od rakova","rakovi, salata, kukuruz, limun, rajčice, goma wakame, krastavci, nori alge, rakovica, sezam, mrkva, tabiko, maslinovo ulje, avokado, soja",7.5)]))
C.append(sec("Taco", [
 ("28. Sushi taco losos","losos, sushi riža, nori alge, krastavci, mrkva, avokado, sezam, badem, tapiko, umak od unagi, kečap, avokado i japanese mayo",7.5),
 ("29. Sushi taco unagi","unagi, sushi riža, nori alge, krastavci, mrkva, avokado, sezam, pahuljice od tune, umak od unagi, kečap, avokado i japanese mayo",7.5),
 ("30. Sushi taco rakovi","rakovi, sushi riža, nori alge, krastavci, mrkva, avokado, sezam, badem, goma wakame, umak od unagi, kečap, avokado i japanese mayo",7.0),
 ("31. Sushi taco tuna","kuhana tuna i kukuruz, sushi riža, nori alge, krastavci, mrkva, avokado, sezam, umak od unagi, kečap, avokado i japanese mayo",7.0),
 ("32. Sushi ebi tempura taco","ebi tempura, sushi riža, nori alge, krastavci, mrkva, avokado, sezam, umak od unagi, tartar, kečap, thousand island umak, avokado i japanese mayo",7.0),
 ("33. Sushi taco piletina","piletina tempura, sushi riža, nori alge, krastavci, mrkva, avokado, sezam, tapiko, umak od unagi, kečap, thousand island umak, tartar i japanese mayo",6.5)]))
C.append(sec("Poke bowl", [
 ("34. Losos poke","sushi riža, edamame, goma wakame, krastavci, mrkva, avokado, đumbir, sezam, kataifi, prženi luk, badem, pistacija, umak od unagi, majoneza, kečap, avokado, mango umak",14.5),
 ("35. Unagi poke","unagi, sushi riža, edamame, goma wakame, krastavci, mrkva, avokado, sezam, kataifi, prženi luk, badem, pistacija, umak od unagi, majoneza, kečap, avokado, mango umak",14.5),
 ("36. Ebi tempura poke","ebi tempura, sushi riža, edamame, goma wakame, krastavci, mrkva, avokado, sezam, kataifi, prženi luk, badem, umak od unagi, tartar, majoneza, kečap, mango umak, thousand island umak",14.5),
 ("37. Piletina poke","pohana piletina, sushi riža, edamame, goma wakame, krastavci, mrkva, avokado, sezam, kataifi, prženi luk, badem, umak od unagi, tartar, majoneza, kečap, mango umak, thousand island umak",13.5),
 ("38. Tuna poke","kuhana tuna i kukuruz, sushi riža, edamame, goma wakame, krastavci, mrkva, avokado, sezam, kataifi, prženi luk, badem, tapiok, umak od unagi, majoneza, tartar, kečap, mango umak",14.0)]))
C.append(sec("Sushi krafna", [
 ("39. Sushi krafna losos","losos, sushi riža, avokado, goma wakame, nori alge, sezam, badem, pistacija, tabiko, umak od japanese mayo, unagi, kečap, markuja",12.0),
 ("40. Sushi krafna unagi","unagi, sushi riža, avokado, goma wakame, nori alge, sezam, badem, pistacija, umak od manga, japanese mayo, unagi, kečap",12.0),
 ("41. Sushi krafna ebi tempura","ebi tempura, sushi riža, krastavci, goma wakame, nori alge, sezam, badem, pistacija, umak od manga, tartar, japanese mayo, unagi, kečap",12.5),
 ("42. Sushi krafna piletina","pohana piletina, sushi riža, goma wakame, nori alge, sezam, badem, pistacija, umak od breskve, tartar, japanese mayo, unagi, kečap",10.5),
 ("43. Sushi krafna rakovi","rakovi i losos, sushi riža, goma wakame, nori alge, sezam, badem, pistacija, umak od jagode, tartar, japanese mayo, unagi, kečap",11.5)]))
C.append(sec("Sushi burger", [
 ("44. Sushi burger losos","losos, sushi riža, krem sir, avokado, krastavci, sezam, badem, umak od unagi i japanese mayo",10.5),
 ("45. Sushi burger tuna","kuhana tuna, sushi riža, krem sir, avokado, krastavci, sezam, badem, umak od unagi i japanese mayo",10.5),
 ("46. Sushi burger ebi tempura","ebi tempura, sushi riža, krem sir, avokado, krastavci, sezam, badem, umak od unagi i japanese mayo",10.0),
 ("47. Sushi burger piletina","piletina, sushi riža, krem sir, avokado, krastavci, sezam, badem, umak od unagi i japanese mayo",9.0)]))
C.append(sec("Hand roll", [
 ("48. Hand roll losos","losos, sushi riža, krem sir, mrkva, krastavci, sezam, umak od japanese mayo i unagija",9.5),
 ("49. Hand roll ebi tempura","kozice, sushi riža, krem sir, mrkva, krastavci, sezam, avokado, umak od japanese mayo i unagija",9.0),
 ("50. Hand roll piletina","piletina, sushi riža, krem sir, mrkva, krastavci, sezam, umak od japanese mayo, unagija, huancaina",9.0),
 ("51. Hand roll tuna","kuhana tuna i kukuruz, sushi riža, krem sir, mrkva, krastavci, sezam, avokado, umak od japanese mayo i unagija",9.5),
 ("52. Hand roll rakovi","rakovi i losos, sushi riža, krem sir, mrkva, krastavci, sezam, avokado, umak od japanese mayo i unagija",9.5),
 ("53. Hand roll unagi","unagi, sushi riža, krem sir, mrkva, krastavci, sezam, avokado, umak od japanese mayo i unagija",9.5)],
 note="Sa sushipop kutijom 1,50 € dodatno"))
C.append(sec("Panko hand roll", [
 ("54. Hand roll losos","pohani losos, sushi riža, krem sir, mrkva, krastavci, sezam, umak od japanese mayo i unagija",9.0),
 ("55. Hand roll ebi tempura","pohane kozice, sushi riža, krem sir, mrkva, krastavci, sezam, avokado, umak od japanese mayo i unagija",8.5),
 ("56. Hand roll piletina","pohana piletina, sushi riža, krem sir, mrkva, krastavci, sezam, avokado, umak od japanese mayo, unagija, huancaina",8.5),
 ("57. Hand roll tuna","pohana kuhana tuna i kukuruz, sushi riža, krem sir, mrkva, krastavci, sezam, avokado, umak od japanese mayo i unagija",9.0),
 ("58. Hand roll rakovi","pohani rakovi i losos, sushi riža, krem sir, mrkva, krastavci, sezam, avokado, umak od japanese mayo i unagija",9.0),
 ("59. Hand roll unagi","pohani unagi, sushi riža, krem sir, mrkva, krastavci, sezam, avokado, umak od japanese mayo i unagija",9.0)],
 note="Sa sushipop kutijom 1,50 € dodatno"))
C.append(sec("Bao", [
 ("60. Bao buns piletina (2 kom)","piletina, salata, mrkva, krastavci, goma wakame, badem, umak od teriyaki, majoneza, kečap",7.5),
 ("61. Bao buns patka (2 kom)","patka, salata, mrkva, krastavac, goma wakame, badem, umak od teriyaki, majoneza, kečap",8.0),
 ("62. Bao buns kozice (2 kom)","kozice, salata, mrkva, krastavci, goma wakame, badem, umak od teriyaki, majoneza, kečap",8.0)]))
C.append(sec("Palačinke i rou jia mo", [
 ("63. Pržena palačinka s kozicama","kozice, jaja, krastavci, mladi luk, sezam, umak od teriyakija i unagi",7.5),
 ("64. Pržena palačinka s piletinom","piletina, jaja, mladi luk, krastavci, sezam, umak od teriyakija i unagi",7.0),
 ("65. Pržena palačinka s patkom","patka, jaja, mladi luk, krastavci, sezam, umak od teriyakija i unagi",7.5),
 ("66. Rou jia mo od piletine","piletina, krastavci, umak od teriyakija i unagi",7.0),
 ("67. Rou jia mo od patke","patka, krastavci, umak od teriyakija i unagi",7.5),
 ("68. Rou jia mo od svinjetine","svinjetina, krastavci, umak od teriyakija i unagi",6.5)]))
C.append(sec("Ramen i udon", [
 ("69. Hot ramen","piletina, jaja, salata, rajčice, alge, edamame, sir",13.5),
 ("70. Butak ramen blagi ili ljuti","piletina, jaja, salata, rajčice, alge, edamame, sir",12.5),
 ("71. Udon rezanci","pohana piletina, jaja, salata, krastavci, rajčice",12.5)]))
C.append(sec("Piletina i patka", [
 ("72. Hrskava piletina i riža","piletina, riža, vrhnje, mrkva, krastavci, sezam, rajčice, brokula, edamame, salata",10.0),
 ("73. Hrskava patka i riža","patka, riža, mrkva, vrhnje, krastavci, sezam, rajčice, brokula, edamame, salata",12.5),
 ("74. Patka s palačinkom","patka, sushi riža, sezam, krastavci, mladi luk, hoisin umak",20.0)]))
C.append(sec("Tao chef sushi pizza", [
 ("8888. Tao chef sushi pizza","tuna, losos, piletina, ebi tempura, sushi riža, nori alge, crvena rotkvica, avokado, pistacije, krema sir, kukuruz, goma wakame, rajčica, krastavac, masline, sezame, pahuljice od palamide, umak od tisuću otoka, avokado, japanski mayo, burger umak, unagi, tartar",29.0)],
 note="Rezervacija jedan dan unaprijed"))
C.append(sec("Desert", [
 ("75. Mochi (4 kom)",6.5),("76. Pohani sladoled vanilija ili čokolada",4.0),("77. Bao krema od jaja (3 kom)",3.0),
 ("78. Bao krema od crvenog graha (2 kom)",3.0),("79. Peciva od bundeve (4 kom)",5.0),("80. Sezam loptica (4 kom)",5.0),("81. Melona mango sladoled",3.0)]))
C.append(sec("Umaci", [("Majoneza",1.0),("Kečap",1.0),("Thousand island preljev",1.0),("Slatko-ljuti",1.0),("Cezar preljev",1.0)]))
C.append(sec("Sokovi", [("Coca-Cola 0,25 l",3.2),("Coca-Cola Zero 0,25 l",3.2),("Fanta 0,25 l",3.2),("Bitter lemon 0,25 l",3.2),("Tangerina 0,25 l",3.2),("Sprite 0,25 l",3.2),("Fuze Tea ledeni čaj 0,25 l",3.2),
 ("Cappy juice 0,2 l",3.2),("Hidra 0,5 l",3.5),("Romerquelle obična 0,33 l",2.5),("Romerquelle gazirana 0,33 l",2.5),("Romerquelle limunska trava 0,33 l",2.5),("Kineski sok 0,31–0,5 l",3.5),("Kineski sok 0,9 l",6.5)]))
C.append(sec("Pivo", [("Točeni Heineken 0,25 l",3.0),("Točeni Heineken 0,5 l",4.5),("Karlovačko 0,5 l",3.2),("Tsingtao 0,33 l",3.0),("Tsingtao 0,64 l",4.5),("Zhujiang 0,6 l",4.5),("Asahi 0,5 l",5.0),("Kirin Ichiban 0,5 l",5.0),("Sapporo 0,65 l",6.5)]))
C.append(sec("Rakija", [("Sake 175 ml",4.0),("Takara plum 175 ml",5.5),("Jinko 350 ml",12.5),("Green plum wine 750 ml",22.0),("Peach wine 750 ml",22.0)]))
C.append(sec("Vino", [("Bijelo: Malavayija Tomaz Avangarde 0,75 l",29.0),("Bijelo: Josić Graševina 0,75 l",29.0),("Crno: Josić Cuvée 0,75 l",35.0),("Crno: Korlat 0,75 l",35.0)]))
C.append(sec("Kava", [("Espresso",1.8),("Kava s mlijekom",2.0),("Cappuccino",2.0)]))
json.dump({"placeholder": False, "categories": C}, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print(sum(len(c["items"]) for c in C), "items")
