"""Recalculate the bookshop examples. Only Python's standard library is needed."""
from math import exp, log, isclose
from fractions import Fraction as F

def check(lesson, result, expected):
    if isinstance(expected, tuple):
        assert len(result) == len(expected)
        assert all(isclose(a, b, abs_tol=1e-10) for a,b in zip(result,expected)), lesson
    else:
        assert isclose(result,expected,abs_tol=1e-10), lesson
    def display(v):
        return f'{v:.10g}' if isinstance(v,float) else str(v)
    values = result if isinstance(result,tuple) else (result,)
    print(lesson, ' / '.join(map(display,values)))

def inspections(cut):
    # Values are scores, not percentages.
    batch = [(90, True), (70, False), (55, True), (50, False), (30, False), (10, False)]
    review = sum(s>=cut for s,_ in batch)
    false_alert = sum(s>=cut and not broken for s,broken in batch)
    miss = sum(s<cut and broken for s,broken in batch)
    return review, false_alert, miss

def costs(requests):
    # Work in fen, then convert to yuan.
    return (60000+requests)/100, (4*requests)/100

def mae(yhat, y):
    return F(sum(abs(a-b) for a,b in zip(yhat,y)),len(y))

def learn(rate):
    x, target, start = 2,4,1
    diff = x*start-target
    gradient = diff*x
    new = start-rate*gradient
    prediction = new*x
    return diff**2/2,gradient,new,prediction,(prediction-target)**2/2

def latency(prefill):
    first = 0.3+prefill+0.1
    return first,first+20*0.05

if __name__ == '__main__':
    check('A0 remaining', 2-1-1, 0)
    check('G0 hours earlier', 21-18, 3)
    check('B0 observed / recorded / wanted',(6,6+2,6+4),(6,8,10))
    check('C0 click ratio / CTR %',(30/10,10/100*100,30/500*100),(3,10,6))
    check('J0 accuracy / recall / alternative accuracy',(99/100,0/1,(99-4+1)/100),(.99,0,.96))
    check('L0 transactions / balance',(300+80+35,300-80),(415,220))
    check('D1 edge response',(2*-1+8,8*-1+8),(6,0))
    visible=lambda t: .2<=t<.4
    check('F1 page seen at 30 and 2 frames/s',tuple(int(any(visible(i/fps) for i in range(fps))) for fps in (30,2)),(1,0))
    check('I1 reward',(3-5,2-0),(-2,2))
    for cut,want in [(0,(6,4,0)),(50,(4,2,0)),(55,(3,1,0)),(80,(1,0,1)),(95,(0,0,2))]:
        check(f'J1 {cut} checks / false alerts / misses',inspections(cut),want)
    check('K1 weights in decimal GB',tuple(10**9*b/10**9 for b in (2,1)),(2,1))
    check('L1 hosting at 10,000',costs(10000),(700,400))
    check('L1 break-even requests',60000/(4-1),20000)
    check('L1 hosting at 20,000',costs(20000),(800,800))
    check('A2 shortcut / main / blocked shortcut',(2+3,3+5,2+3+6),(5,8,11))
    check('B2 response / positive / lower / upper',(20/100,18/20,18/100,(18+80)/100),(.2,.9,.18,.98))
    a,b=[4,8,6],[5,6,7]
    check('C2 MAE last week / this week',(mae(a,a),mae(b,a),mae(a,b),mae(b,b)),(0,F(4,3),F(4,3),0))
    check('D2 loss / gradient / weight / prediction / loss',learn(.1),(2,-4,1.4,2.8,.72))
    check('D2 at minimum',learn(.25)[-1],0)
    check('D2 overshoot',learn(.6)[-1],3.92)
    check('F2 length and scores',((.8**2+.6**2)**.5,1*1+0*0,1*.8+0*.6),(1,1,.8))
    e1,e2=exp(log(3)),exp(0)
    p,q=e1/(e1+e2),e2/(e1+e2)
    check('E2 attention',(p,q,p*8+q*4),(.75,.25,7))
    check('I2 rewards / mean time',(-(2+6),-5,2+6*.5),(-8,-5,5))
    check('J2 expected / observed / gap in percentage points',(.8*50,30/50,(.8-30/50)*100),(40,.6,20))
    check('K2 short input',latency(.2),(.6,1.6))
    check('K2 long input',latency(1.2),(1.6,2.6))
    check('L2 before / after / minutes saved',(120+15,35+40,120+15-35-40),(135,75,60))

    # Book club, branch rollout and industry evidence.
    check('B3 absolute error',abs(90-84),6)
    check('C3 available choices and shortlist',(6-3,6-3-1),(3,2))
    w = learn(.1)[2]
    gradient = (2*w-4)*2
    check('D3 second step and loss on another case',(gradient,w-.1*gradient,(2*w-2)**2/2),(-2.4,1.64,.32))
    check('E3 sequential sampling', .60*.70,.42)
    check('I3 controlled move / slippage',(3-2,3-1.5),(1,1.5))
    total=18+6+24+12
    check('K3 total / incoming / resolved / lower success',(total,total/100,total/80,total/60),(60,.6,.75,1))
    net=lambda batches:(72-60)*batches-30
    check('L3 savings and payback',(net(2),net(3),120/net(3)),(-6,6,20))
    check('C4 click rates',(80/1000,5/50),(.08,.1))
    check('I4 matte / shiny',(19/20,14/20),(.95,.7))
    check('J4 all callers / requested transfers',(18/100,24/100,18/20,24/40),(.18,.24,.9,.6))
    cheap=80-5+2
    service=cheap*.2+(100-cheap)*1
    check('K4 service / light rework / heavy rework',(service,service+2*15,service+2*40),(38.4,68.4,118.4))
    check('L4 months / net at six months',(2400/(900-600),6*(900-600)-2400),(8,-600))
    check('C5 books kept / click rate delta pp',(12-2,14-5,45-30),(10,9,15))
    check('D5 decimal GB under 2-byte assumption',(35*2,3*2),(70,6))
    check('E5 runs per version',20*3,60)
    check('F5 recall / precision / misses',(8/10,8/28,10-8),(.8,F(2,7),2))
    check('G5 supported answers',(8*(6/8),6*(6/6)),(6,6))
    check('H5 reported / pass / handoff / stalled',(80,(80-10)/80,15,100-80-15),(80,.875,15,5))
    done=882+60
    check('I5 throughput',(882/900,60/100,done/1000,(1000-done)*3,done/8,done/7.5),(.98,.6,.942,174,117.75,125.6))
    check('J5 observed resolutions',(28/40,32/40),(.7,.8))
    check('K5 server and full mean Wh',(12000/30000,15000/30000),(.4,.5))
    check('L5 staff minutes',(100*6,150*4,150*4+60),(600,600,660))
