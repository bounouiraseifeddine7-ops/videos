R,G='R','G'
def S(spoken,t1,t2,c,prop,data=(),pose=None):
    return (spoken,t1,t2,RED if c=='R' else GT,prop,list(data),pose or ('stress' if c=='R' else 'idle'))
def end(q,t1,t2): return S(q+" Tell me in the comments, and follow for daily focus tips.",t1,t2,G,'end',(),'wave')
V.update({
'buddy':[
S("2027 is coming, buddy. And motivation alone is not going to save you.","2027 is coming","buddy",R,'clock',['00:00']),
S("Last January you had big plans. New notebook. New pens. New you.","Last","January",R,'cards',['new notebook','new pens','new me','big plans']),
S("By February, the notebook was empty, and the phone was full.","By","February",R,'phone'),
S("This time, don't wait to feel ready. Decide what you will do before the day starts.","This time","decide early",G,'swap',['When I feel ready','At 7 pm, at my desk']),
S("Write it like this. At seven, at my desk, I study math for twenty minutes.","Time, place,","task",G,'paper',['time: 7 pm','place: my desk','task: math','length: 20 min'],'write'),
S("A clear plan means less arguing with yourself.","No more","arguing",G,'list',['when','where','what']),
S("Keep your phone in another room for those twenty minutes.","Phone","goes out",G,'clock',['20:00']),
S("Then mark the day with one cross. That's your proof.","Mark","your day",G,'list',['Monday: done','Tuesday: done','Wednesday: done'],'write'),
end("What time will you start tomorrow?","What's your","start time?")],
'leave':[
S("Leave these study habits in 2026. Number one might hurt.","Leave it","in 2026",R,'cards',['guilt','all or nothing','comparing','perfect notes'],'wave'),
S("Number one. Making your notes beautiful, instead of learning them.","Number 1","pretty notes",R,'paper',['title in 3 colors','highlight all','rewrite neatly']),
S("Pretty pages feel like progress. But can you explain them with the page closed?","Can you","explain it?",R,'swap',['Copy it nicely','Explain it aloud']),
S("Number two. All or nothing. If I can't study three hours, I won't study at all.","Number 2","all or nothing",R,'clock',['3:00:00']),
S("Ten minutes still counts. It keeps the door open.","10 minutes","counts",G,'clock',['10:00']),
S("Number three. Comparing your day one to someone else's day one hundred.","Number 3","comparing",R,'bars',['your day 1','their day 100','the real you']),
S("Compare yourself with last week. That's the fair race.","Race","last week",G,'bars',['last week','this week','next week']),
S("Number four. Feeling guilty all evening, instead of starting now.","Number 4","guilt",R,'phone'),
S("Guilt doesn't finish chapters. One small step does.","One small","step",G,'list',['open the book','read one page','close the guilt']),
end("Which habit stays in 2026?","Which one","stays?")],
'recap':[
S("I haven't done much this year. If that's what you're thinking, watch this.","I haven't done","much...",R,'cards',['so behind','wasted year','too late','everyone else'],'stress'),
S("Your brain often remembers what you missed more loudly than what you did.","The misses","are loud",R,'bars',['mistakes','missed goals','small wins']),
S("So let's count properly. Take a paper, and write twelve lines, one for each month.","12 months","12 lines",G,'paper',['January','February','March','April'],'write'),
S("Open your photos and your messages. They help you remember.","Check your","photos",G,'phone',(),'idle'),
S("Did you pass a test? Learn a recipe? Help a friend? Write it down.","Small wins","count",G,'list',['passed a test','learned a recipe','helped a friend'],'write'),
S("Did you get through a hard month? That counts too.","You got","through it",G,'list',['hard month','still here','still trying']),
S("Now pick one thing that worked, and take it with you.","Keep what","worked",G,'swap',['Regret everything','Repeat one win']),
S("And pick one thing that didn't, and change it, without insulting yourself.","Change","one thing",G,'swap',['I am hopeless','I need a new method']),
end("What's one small win from your year?","Your","small win?")],
'juststop':[
S("Just stop. Stop planning your study routine for the third time today.","Just","stop",R,'cards',['new planner','new app','new colors','new plan'],'stress'),
S("Just stop downloading a new productivity app every time you feel behind.","Just stop","downloading",R,'phone'),
S("Just stop watching study videos for an hour, to get motivated. Yes, even mine.","Yes,","even mine",R,'clock',['1:00:00']),
S("Planning feels safe, because you can't fail at a plan.","Planning","feels safe",R,'swap',['Perfect plan','Messy start']),
S("So here is the rule. Plan for two minutes. Not more.","Plan for","2 minutes",G,'clock',['2:00']),
S("Write three tasks. Put the scariest one first.","3 tasks","hard one first",G,'list',['1. the scary one','2. the next one','3. the easy one'],'write'),
S("Set a timer for twenty minutes, and start the first one, even badly.","Start","badly",G,'clock',['20:00'],'write'),
S("Badly done can be improved. Not started cannot.","Fix it","later",G,'swap',['Not started','Rough draft']),
end("What are you going to start right now?","Start","what?")],
'lockedin':[
S("Nobody is locked in yet. So January is your chance to start quietly.","Nobody is","locked in",G,'cards',['still sleeping','scrolling','next week','after holidays'],'idle'),
S("You don't need to announce it. No big post. No speech.","No big","announcement",G,'swap',['Tell everyone','Just do it']),
S("Choose one block of time that is really yours.","Choose","one block",G,'clock',['45:00']),
S("Before it starts, fill a glass of water, and clear the desk.","Set up","your desk",G,'list',['water','one book','clear desk']),
S("Phone outside the room. Door closed if you can.","Phone","outside",R,'phone'),
S("Work twenty minutes, rest five, then work twenty more.","20, 5,","20",G,'bars',['focus 20','rest 5','focus 20']),
S("During the break, stand up and stretch. Don't open any feed.","Real","breaks",G,'list',['stand up','stretch','no feed']),
S("Do this on five days, and take the weekend lighter.","5 days","a week",G,'list',['Mon to Fri: focus','Saturday: light','Sunday: rest']),
end("Are you locking in this January?","Are you","in?")],
'ready':[
S("2027, I am ready. But first, be honest about how 2026 studying looked.","2027","I am ready",G,'end',(),'wave'),
S("Old you studied in bed, and fell asleep on page two.","Old you:","in bed",R,'paper',['page 1','page 2','zzz...']),
S("New you sits at a table. Bed is for sleeping.","New you:","at a table",G,'swap',['Study in bed','Study at a table']),
S("Old you opened the book and asked, where do I start?","Old you:","lost",R,'cards',['where?','which page?','what first?','help']),
S("New you leaves a note at the end of every session. Next, page forty.","New you:","leaves a note",G,'paper',['next: page 40','exercise 3','ask about graphs'],'write'),
S("Old you waited for the night before the exam.","Old you:","last night",R,'clock',['2:00 AM']),
S("New you reviews a little, several times each week.","New you:","little, often",G,'list',['Sunday','Tuesday','Thursday']),
S("Old you quit after one bad day. New you just shows up again.","New you:","shows up",G,'bars',['week 1','week 2','week 3']),
end("Which new habit will you try first?","Your first","upgrade?")],
'honest':[
S("Honest new year resolutions for students. No fake promises.","Honest","resolutions",G,'cards',['be real','2027','no lies','students'],'wave'),
S("I will not say I'll study eight hours a day. We both know.","Not","8 hours",R,'clock',['8:00:00']),
S("I will study one focused hour, and actually mean it.","One real","hour",G,'clock',['1:00:00']),
S("I will not promise to never touch my phone again.","Not","never",R,'phone'),
S("I will just stop keeping it next to my pillow.","Not by","my pillow",G,'swap',['Phone by the pillow','Phone across the room']),
S("I will ask the question, even if it sounds silly.","Ask the","question",G,'cards',['why?','how?','again please','one example']),
S("I will start the assignment before the deadline starts chasing me.","Start","early",G,'bars',['day 1: start','day 3: improve','day 5: submit']),
S("And when I fail at one of these, I will try again the next day.","Try","again",G,'list',['slipped','restarted','kept going']),
end("Write your most honest resolution.","Your honest","one?")],
'week':[
S("Exams in January? Here is a seven day plan you can actually follow.","Exams soon?","7 day plan",R,'cards',['exams','January','so much','no time']),
S("Day one. List every topic. Mark what you know, shaky, or lost.","Day 1","map it",G,'paper',['topic 1: know','topic 2: shaky','topic 3: lost'],'write'),
S("Day two and three. Attack the lost topics, while you still have time.","Days 2, 3","lost topics",G,'bars',['lost','shaky','known']),
S("Read a little, then close the book, and explain it out loud.","Explain it","out loud",G,'swap',['Read it again','Say it from memory']),
S("Day four and five. Practice questions, especially from older exams.","Days 4, 5","practice",G,'list',['answer alone','check it','fix mistakes'],'write'),
S("Day six. Do one full test with a timer, like the real thing.","Day 6","mock exam",R,'clock',['2:00:00']),
S("Day seven. Light review of your mistakes. Pack your bag. Sleep early.","Day 7","rest well",G,'list',['review mistakes','pack your bag','sleep early']),
S("Don't trade your last night for one more chapter.","Protect","your sleep",R,'bars',['sleep','memory','focus']),
end("Which subject scares you the most?","Which","subject?")],
'scroll':[
S("You said five more minutes. Now it's one in the morning.","5 more","minutes",R,'clock',['1:00 AM']),
S("Endless feeds have no last page. So your brain never gets a stop signal.","No","last page",R,'phone'),
S("Then you wake up tired, and focusing feels twice as hard.","Then you","wake up tired",R,'bars',['sleep','energy','focus']),
S("Don't rely on willpower at midnight. Change the setup at nine.","Change","the setup",G,'swap',['Willpower at 1 AM','Setup at 9 PM']),
S("Charge your phone outside the bedroom.","Charge it","outside",G,'list',['charger in the hall','phone stays there','bed is for sleep']),
S("Use a simple alarm clock, if you have one.","Use an","alarm clock",G,'clock',['7:00']),
S("Keep something boring and calm by the bed, like a paper book.","Keep a","book",G,'paper',['one page','two pages','lights off']),
S("The first night may feel strange. Try it for a week, and notice your mornings.","Try","one week",G,'list',['night 1','night 3','night 7']),
end("What time did you sleep last night?","What time","did you sleep?")],
'fiveam':[
S("You don't need to wake up at five a.m. to have a good year.","No","5 AM needed",R,'clock',['5:00']),
S("Those morning routines look great on video.","Looks great","on video",R,'cards',['ice bath','journal','run','green juice']),
S("But if you sleep at one and wake at five, you are just exhausted.","4 hours","of sleep",R,'bars',['sleep','energy','memory']),
S("Teenagers generally need about eight to ten hours. Adults need at least seven.","Real sleep","needs",G,'list',['teens: 8 to 10 h','adults: 7 h or more','yes, really']),
S("So keep a steady wake up time that lets you sleep enough.","Steady","wake time",G,'clock',['7:00']),
S("Then find your sharpest hour. Morning, afternoon, or evening.","Find your","best hour",G,'bars',['morning','afternoon','evening']),
S("Test each one for three days, and write how focused you felt.","Test it","for yourself",G,'paper',['morning: ?','afternoon: ?','evening: ?'],'write'),
S("Put your hardest subject in your best hour. That's your routine.","Hard work,","best hour",G,'swap',["Copy their routine",'Build your own']),
end("Are you a morning person, or a night person?","Morning or","night?")]})
def X(n,a,b): V[n]=V[n][:-1]+[a,b]+V[n][-1:]
X('buddy',S("If you miss a day, don't restart next Monday. Restart the very next day.","Missed a day?","restart now",G,'list',['missed: fine','next day: back']),
 S("Small and repeated will usually beat huge and abandoned.","Small beats","huge",G,'bars',['huge, once','small, daily']))
X('leave',S("Keep your notes short. A question on one side, and the answer on the other.","Short notes","that test you",G,'swap',['Long summaries','Question and answer']),
 S("Test yourself with them. Missed answers show you where to work next.","Test","yourself",G,'list',['right: move on','wrong: review']))
X('recap',S("Notice how far you've come with things that once felt hard.","Once hard,","now normal",G,'bars',['back then','today']),
 S("Put the list somewhere you can see it, for the days you doubt yourself.","Keep it","visible",G,'paper',['my year','what worked','what I learned']))
X('juststop',S("Just stop waiting for the perfect mood. The mood often shows up after you begin.","Mood comes","after",G,'swap',['Mood, then work','Work, then mood']),
 S("And when the timer ends, write the next step, so tomorrow starts easier.","Leave the","next step",G,'paper',['next: page 12','exercise 2']))
X('lockedin',S("Tell yourself the goal before each block. One chapter, or five exercises.","Set one","target",G,'swap',['Study a bit','Solve 5 exercises']),
 S("At the end, check it off. Small proof builds real confidence.","Check it","off",G,'list',['block 1: done','block 2: done','block 3: done']))
X('ready',S("Old you studied with ten tabs open. New you keeps one thing on the desk.","New you:","one thing",G,'swap',['Ten tabs open','One book open']),
 S("You don't need a new personality. You need a few new defaults.","Just new","defaults",G,'list',['table, not bed','phone away','start small']))
X('honest',S("I will not copy someone's perfect routine. I'll build one that fits my life.","My own","routine",G,'swap',['Their routine','My routine']),
 S("And I will rest without feeling guilty, after the work is done.","Rest","without guilt",G,'clock',['15:00']))
X('week',S("Each evening, spend five minutes testing what you studied that day.","Every evening","5 minute test",G,'clock',['5:00']),
 S("Keep your meals and breaks. A tired brain reads, but remembers little.","Eat, drink,","take breaks",G,'list',['breakfast','water','short walk']))
X('scroll',S("Set an alarm at night, not only in the morning. It means, the phone goes to sleep.","A bedtime","alarm",G,'clock',['21:30']),
 S("If you can't sleep, don't open the feed. Get up, sit somewhere dim, and read.","Can't sleep?","no feed",G,'list',['get up','dim light','read a little']))
X('fiveam',S("Weekends count too. Try not to shift your wake up time by many hours.","Weekends","too",G,'bars',['weekdays','weekend']),
 S("A routine you can keep is better than a perfect one you quit on Friday.","Keep it","realistic",G,'swap',['Perfect for 3 days','Good for months']))
