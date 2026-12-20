AI-ийн нэр, загвар: ChatGPT Codex, GPT-6
Огноо: 2026-12-20

Prompt (raw):
PII агуулаагүй, бүрэн зохиомол 20 хэрэглэгчийн CSV үүсгэ. Баганын дараалал name,email,age,country,role. example.test домэйн хэрэглэж болно. Хүчинтэй, давхардалгүй email, 0 < age < 120, бүх талбар дүүрэн байг. Зөвхөн CSV гарга.

AI хариу (raw):
name,email,age,country,role
Naraa Altan,naraa.altan@example.test,28,Mongolia,analyst
Temuulen Erdene,temuulen.erdene@example.test,34,Mongolia,engineer
Sarnai Baatar,sarnai.baatar@example.test,24,Japan,designer
Bilguun Tseren,bilguun.tseren@example.test,41,Canada,manager
Anu Munkh,anu.munkh@example.test,31,Mongolia,teacher
Munkhjin Gan,munkhjin.gan@example.test,26,Korea,developer
Enkhjin Dul,enkhjin.dul@example.test,37,Germany,analyst
Orgil Bat,orgil.bat@example.test,29,France,engineer
Solongo Naran,solongo.naran@example.test,22,Mongolia,designer
Tengis Amar,tengis.amar@example.test,45,Australia,manager
Uyangaa Sukh,uyangaa.sukh@example.test,33,Japan,teacher
Bilegt Dorj,bilegt.dorj@example.test,27,Canada,developer
Misheel Tuv,misheel.tuv@example.test,39,Mongolia,analyst
Khulan Oyun,khulan.oyun@example.test,25,Korea,engineer
Ariunbold Bayar,ariunbold.bayar@example.test,52,Germany,manager
Delgermaa Enkh,delgermaa.enkh@example.test,30,France,teacher
Erkhembayar Nats,erkhembayar.nats@example.test,36,Australia,developer
Nomin Zaya,nomin.zaya@example.test,23,Mongolia,designer
Altangerel Munkh,altangerel.munkh@example.test,48,Japan,analyst
Bayarmaa Tsend,bayarmaa.tsend@example.test,32,Canada,engineer
Хүний шалгалт: эхний өгөгдөл check_data.py-ээр асуудалгүй гарсан. Дахин генераци шаардлагагүй. users-bad.csv-ийг AI биш, шалгагчийн илрүүлэлтийг шалгахын тулд гараар зориуд алдаатай хийсэн.



## Prompt-ын хоёр дахь хувилбар

Prompt v2: “20 мөрийг дахин зохио. CSV header яг name,email,age,country,role байна. Мөр бүрд латин үсгийн зохиомол нэр, цорын ганц `firstname.lastname@example.test` хаяг, бүхэл нас 18–65, country ба role утга заавал байна. Нэг email-ийг давтахгүй, хоосон багана гаргахгүй. CSV-ээс өөр текст бүү нэм.”

AI хариу v2 (raw):
name,email,age,country,role
Amina Sol,amina.sol@example.test,27,Mongolia,analyst
Batsaikhan Munkh,batsaikhan.munkh@example.test,35,Japan,engineer
Chinara Enkh,chinara.enkh@example.test,42,Canada,designer
Dulguun Ari,dulguun.ari@example.test,23,Germany,manager
Erdene Tsol,erdene.tsol@example.test,31,France,teacher
Faraa Nomin,faraa.nomin@example.test,29,Australia,developer
Ganaa Sukh,ganaa.sukh@example.test,38,Mongolia,analyst
Hulan Zaya,hulan.zaya@example.test,26,Japan,engineer
Ider Bayar,ider.bayar@example.test,44,Canada,designer
Jargal Enkh,jargal.enkh@example.test,33,Germany,manager
Khuslen Amar,khuslen.amar@example.test,21,France,teacher
Lkhagva Dorj,lkhagva.dorj@example.test,47,Australia,developer
Munkh Tana,munkh.tana@example.test,36,Mongolia,analyst
Naraa Temu,naraa.temu@example.test,25,Japan,engineer
Oyun Delger,oyun.delger@example.test,53,Canada,designer
Purev Misheel,purev.misheel@example.test,30,Germany,manager
Qulan Saran,qulan.saran@example.test,40,France,teacher
Rinchen Tuv,rinchen.tuv@example.test,24,Australia,developer
Selenge Nom,selenge.nom@example.test,32,Mongolia,analyst
Tengis Uugan,tengis.uugan@example.test,28,Japan,engineer

Хүний шалгалт: check_data.py дахин ажиллуулж үр дүнг results/check-v2.txt-д хадгалсан.
