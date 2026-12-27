import json, os
D='/tmp/dreamt/kit11/'
S=json.load(open('/tmp/dreamt/stories11.json'))
L,R='\u201c','\u201d'
def short(e):
    return f"{e['head']}\n\n{e['body']}\n\n{e['quote']}"
lead=("Google, Frankenstein and \u201cYesterday\u201d all began as dreams.\n\n"
      "So did a Nobel Prize, a nation\u2019s protest and a postman\u2019s palace.\n\n"
      "Sixteen stories from the record, and what each dreamer did with the dream:")
close="How have dreams shaped your life?\n\nAnd how are you learning to bring their power into your waking world?"
X=[lead]+[short(e) for e in S]+[close]
out=[]
for i,t in enumerate(X):
    if i==0: assert len(t)<=280
    tag='Lead post (image: cover, slide 1)' if i==0 else ('Reply, no image' if i==len(X)-1 else f'Reply {i} (story slide {i+2})')
    out.append(f"[{i}] {tag} ({len(t)} chars)\n{t}")
open(D+'x_thread.txt','w').write("\n\n-----\n\n".join(out)+"\n")
src=["Larry Page, Commencement address, University of Michigan, 2009",
"Paul McCartney, The Beatles Anthology, 2000",
"Mary Shelley, Introduction to Frankenstein, 1831 edition",
"Albrecht D\u00fcrer, inscription on his dream watercolour, 1525 (Kunsthistorisches Museum, Vienna)",
"Keith Richards, Fresh Air, NPR, 2010; Life (memoir), 2010",
"Otto Loewi, \u201cAn Autobiographic Sketch\u201d, Perspectives in Biology and Medicine, 1960",
"Han Kang, Nobel lecture, 7 December 2024 (nobelprize.org)",
"August Kekul\u00e9, address at the Benzene Festival, Berlin, 1890",
"The Dream Stele of Thutmose IV, Giza (trans. in Records of the Past, 1889)",
"Robert Louis Stevenson, \u201cA Chapter on Dreams\u201d, 1888",
"M. K. Gandhi, An Autobiography, Part V, ch. 30",
"Lacaux et al., \u201cSleep onset is a creative sweet spot\u201d, Science Advances, 2021",
"Frederik van Eeden, \u201cA Study of Dreams\u201d, Proceedings of the Society for Psychical Research, 1913",
"Keith Hearne, PhD research, University of Hull, 1975 (dreamer: Alan Worsley)",
"Virgil Abloh, \u201cNaomi Campbell Meets Virgil Abloh\u201d, British Vogue",
"Ferdinand Cheval, interview in The Wide World Magazine, 1919; his inscription on the Palais Id\u00e9al, 1879 to 1912"]
cred=("Images: Google\u2019s first server, Christian Heilmann, CC BY 2.0. McCartney, UPI, 1964, public domain. "
"Richards, Los Angeles Times, 1965, CC BY 4.0, toned. Henry Dale and Otto Loewi, Wellcome Collection, CC BY 4.0. "
"Han Kang, John Sears, 2024, CC BY-SA 4.0, toned. Kek\u00fal\u00e9\u2019s benzene ring, 1872. The Sphinx, Maison Bonfils, 1870s. "
"Richard Mansfield as Jekyll and Hyde, Henry Van der Weyde. Edison napping, 1912, Thomas Edison National Historical Park. "
"Illustrative REM recording, NascarEd, CC BY-SA 3.0, adapted. Virgil Abloh, Myles Kalus Anak Jihem, CC BY-SA 4.0, toned. "
"Palais Id\u00e9al: Beno\u00eet Prieur, 2014, CC0, toned. All others public domain.").replace('Kek\u00fal\u00e9','Kekul\u00e9')
hook=("Google, Frankenstein and \u201cYesterday\u201d all began as dreams. So did a Nobel Prize, a nation\u2019s protest and a postman\u2019s palace.\n\n"
"Sixteen stories from the record: what each person dreamt, and what they did with it.\n\n"
"Have you ever made something from a dream?")
ig=hook+"\n\nSources\n"+"\n".join(f"{i+1}. {s}" for i,s in enumerate(src))+"\n\n"+cred+"\n\n#dreams #luciddreaming #creativity\n"
open(D+'caption_instagram.txt','w').write(ig)
tt=("Google, Frankenstein and \u201cYesterday\u201d all began as dreams. Sixteen stories from the record. "
"Have you ever made something from a dream? #dreams #luciddreaming #history\n")
open(D+'caption_tiktok.txt','w').write(tt)
VO=[("Cover, 0:00","Google, Frankenstein and \u201cYesterday\u201d all began as dreams."),
("Google","Larry Page, twenty-three, wakes from a dream: download the whole web, keep only the links. He writes all night. It leads to Google."),
("Yesterday","Paul McCartney wakes with a whole melody. For weeks he asks friends if they know it. No one does. It becomes \u201cYesterday\u201d."),
("Frankenstein","1816. Mary Shelley, eighteen, has no ghost story. One night, eyes shut, she sees a student kneeling beside the thing he made."),
("D\u00fcrer","1525. Albrecht D\u00fcrer dreams of water falling from the sky. He wakes trembling and paints it that morning."),
("Satisfaction","1965. Keith Richards wakes, plays a riff into the tape recorder by his bed, and falls back asleep. The tape holds \u201cSatisfaction\u201d, then forty minutes of snoring."),
("Loewi","1921. Otto Loewi dreams an experiment and can\u2019t read his notes. The next night it returns. He goes straight to the lab. It shows that nerves signal with chemicals, and helps win a Nobel Prize."),
("Han Kang","2014. Han Kang dreams of black tree stumps on a snowy plain, and the sea rushing in. She writes it down. Seven years later, the dream has become We Do Not Part."),
("Kekul\u00e9","Kekul\u00e9 said he dozed by the fire and saw atoms twist like snakes, until one seized its own tail. The benzene ring. Or so he told it."),
("Sphinx","Around 1400 BC. An inscription between the Sphinx\u2019s paws records the story. A prince rests beside the half-buried Sphinx and dreams it speaks: clear the sand, and the throne is yours. He becomes Thutmose the Fourth."),
("Stevenson","1885. Robert Louis Stevenson needs a story. On the second night of searching, he dreams Jekyll and Hyde."),
("Gandhi","1919. Between sleep and waking, Gandhi sees a day when all of India stops work. The nationwide hartal follows on the sixth of April."),
("Paris study","2021. Scientists in Paris test Edison\u2019s nap trick. People who slip into the first stage of sleep are nearly three times as likely to find the hidden shortcut as those who stay awake."),
("van Eeden","1897. Frederik van Eeden realises, inside a dream, that he is dreaming. In a 1913 paper, he calls these experiences lucid dreams."),
("Hearne","1975. From inside a lucid dream, Alan Worsley moves his eyes left, right. The agreed signals appear on the sleep record."),
("Abloh","2018. Louis Vuitton names Virgil Abloh artistic director. How did he get the job? I dreamt about it, he says. I willed it into fruition."),
("Cheval","1879. A country postman who has day-dreamed of a palace on his rounds trips on a strange stone. He takes it home. Thirty-three years later, the Palais Id\u00e9al stands in his garden."),
("Close","How have dreams shaped your life? And how are you learning to bring their power into your waking world? Live the dream awake.")]
open(D+'voiceover.txt','w').write("\n\n".join(f"{k}\n{v}" for k,v in VO)+"\n")
words=sum(len(v.split()) for _,v in VO)
json.dump(X,open(D+'x.json','w'),ensure_ascii=False)
print('x posts',len(X),'max',max(map(len,X)),'vo words',words)
