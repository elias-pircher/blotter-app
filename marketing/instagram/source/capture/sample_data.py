# Sample journal data for screenshots. Illustrative only, clearly labelled as sample data in the posts.
import json, base64, sys, random
H = sys.argv[1]
def thumb(n): return 'data:image/jpeg;base64,' + base64.b64encode(open(f'{H}/img/{n}-thumb.jpg','rb').read()).decode()
rnd = random.Random(4)
# (day, time, symbol, side, result, setup, account, shot, note)
T = [
 (2,'15:42','NQ','long','tp','Trend Pullback','main','nq-long','Waited for the pullback into the rising 20 EMA. Entry on the close, stop under the swing low, target 2R.'),
 (3,'09:18','DAX','short','sl','Breakout','eval',None,'Broke the range low but no follow-through. Stop hit. Entry was early, before the candle closed.'),
 (4,'15:51','ES','long','be','Retest','main',None,'Moved the stop to entry after 1R. Price came back. Fine.'),
 (5,'10:04','EURUSD','long','tp','Retest','eval','eu-retest','Clean retest of the London high. Let it run to target.'),
 (6,'15:37','NQ','long','sl','Breakout','main',None,'Chased the breakout. No plan for this one. Logged it anyway.'),
 (9,'09:22','DAX','short','tp','Trend Pullback','eval',None,'Lower high into resistance, entry on the rejection candle.'),
 (10,'15:45','NQ','short','sl','Retest','main',None,'Retest failed. Stop did its job.'),
 (11,'16:02','ES','long','tp','Breakout','main','es-breakout','Range break after the open, held above. Target at 2R.'),
 (12,'10:11','XAUUSD','long','sl','Trend Pullback','eval','gold-sl','Pullback kept going. Stop hit, size was right.'),
 (12,'15:48','NQ','long','tp','Trend Pullback','main',None,'Same setup as last week. Patience paid.'),
 (13,'09:42','DAX','short','tp','Trend Pullback','eval','dax-short','Followed the plan: entry after the candle closed, stop above the last high, target at 2R. Let it run without touching it.'),
 (13,'15:55','NQ','long','tp','Retest','main',None,'Retest of the overnight high, entry on the close.'),
 (16,'15:39','ES','short','be','Breakout','main',None,'Stop to entry at 1R, scratched.'),
 (17,'09:30','EURUSD','short','sl','Breakout','eval',None,'Fakeout. Two candles later it reversed.'),
 (18,'15:44','NQ','long','tp','Trend Pullback','main',None,'Textbook pullback. Nothing to add.'),
 (19,'10:06','DAX','long','sl','Retest','eval',None,'Retest did not hold.'),
 (19,'15:50','ES','long','tp','Retest','main',None,'Held the retest, target hit before lunch.'),
 (20,'15:41','NQ','short','be','Trend Pullback','main',None,'Stop to entry after the first push. Came back.'),
 (23,'09:25','DAX','short','tp','Breakout','eval',None,'Range break, clean follow-through.'),
 (24,'15:47','NQ','long','sl','Breakout','main',None,'Late entry. Second trade of the day would have been revenge, so I stopped.'),
 (25,'10:15','EURUSD','long','tp','Trend Pullback','eval',None,'Pullback to the prior day high.'),
 (25,'15:52','ES','long','be','Retest','main',None,'Scratched at entry.'),
 (26,'15:43','NQ','long','tp','Retest','main',None,'Retest of the opening range high.'),
 (27,'09:35','DAX','short','sl','Trend Pullback','eval',None,'Stop hit. Market was choppy, half day.'),
 (27,'15:40','ES','long','be','Breakout','main',None,'Scratched.'),
]
trades=[]
for i,(d,tm,sym,side,res,setup,acct,shot,note) in enumerate(T):
    t={'id':f't{i:03d}','account':acct,'date':f'2026-11-{d:02d}','time':tm,'symbol':sym,'side':side,'result':res,'setup':setup,'note':note,
       'shots':[f'{shot}.jpg'] if shot else [],'createdAt':1795000000000+i*1000,'updatedAt':1795000000000+i*1000}
    if shot: t['thumb']=thumb(shot); t['thumbRef']=f'{shot}.jpg'
    trades.append(t)
L=[
 ('2026-11-24','Psychology','No second trade after a stop','After the stop on NQ I wanted it back right away. That is the moment to close the platform. One loss is part of the plan, two in a row out of anger is not.'),
 ('2026-11-17','Entry','Wait for the candle to close','Three of my last five stop losses came from entries before the candle closed. The setup is only valid once the candle confirms it.'),
 ('2026-11-12','Risk management','Same risk, every trade','Size by the stop, not by the feeling. Gold needed a wider stop, so smaller size. The loss was exactly what I planned.'),
 ('2026-11-06','Discipline','A breakout without a plan is a guess','Chased a breakout I had not planned in the outlook. If it is not in the outlook, it is not a trade.'),
 ('2026-11-04','Exit','Break even is a result too','Moving the stop to entry at 1R saved two trades this week from becoming losses. Counts as discipline, not as a missed win.'),
]
learnings=[{'id':f'l{i}','date':a,'category':b,'title':c,'text':e,'shots':[],'createdAt':1795000000000+i,'updatedAt':1795000000000+i} for i,(a,b,c,e) in enumerate(L)]
O=[
 ('2026-11-30','NQ','bull','bull','NQ before the New York session','Above 20,800 the bias stays bullish. Target is the weekly high at 20,950. No long below 20,760.','open'),
 ('2026-11-27','DAX','bear','bear','DAX, half day','Below the opening range low the bias is short. Thin volume after lunch, one trade at most.','miss'),
 ('2026-11-25','EURUSD','bull','bull','EURUSD into the London open','Holding above the prior day high. Look for a pullback into it, target the weekly high.','hit'),
 ('2026-11-19','ES','bull','bear','ES after the data release','HTF still bullish, LTF lower highs. Wait for the retest before any long.','hit'),
]
outlooks=[{'id':f'o{i}','date':a,'symbol':b,'htf':c,'ltf':d,'title':e,'text':f,'result':g,'shots':[],'createdAt':1795000000000+i,'updatedAt':1795000000000+i} for i,(a,b,c,d,e,f,g) in enumerate(O)]
settings={'theme':'deepsea','name':'','modules':{'learnings':True,'outlooks':True,'backtest':True,'prop':True},
 'accounts':[{'id':'main','name':'Funded 100K','color':'gold'},{'id':'eval','name':'Eval 50K','color':'silver'}],'setupDone':True,'tourDone':True}
data={'trades':trades,'learnings':learnings,'outlooks':outlooks,'backtests':[],'accounts':[],'settings':settings}
open(f'{H}/data.js','w').write('window.SAMPLE='+json.dumps(data)+';')
tp=sum(t['result']=='tp' for t in trades); sl=sum(t['result']=='sl' for t in trades); be=sum(t['result']=='be' for t in trades)
print(len(trades),'trades TP',tp,'SL',sl,'BE',be,'winrate',round(100*tp/(tp+sl)))
