"""working-day schedule and cost workbook."""
from runtime import UI
from phase import launch, require, token, csv_file, checked

from datetime import date, timedelta
from math import isfinite
from workbook import book


def generate(ctx):
    day = date.fromisoformat(ctx.ask('Kickoff YYYY-MM-DD'))
    currency = ctx.ask('Currency code')
    data = ctx.rows('task owner days daily_rate','inputs/tasks.csv')
    rows = [('Task ID','Task','Owner','Start','Finish','Days','Rate',currency)]
    for n,(task,owner,days,rate) in enumerate(data,2):
        days, rate = int(days), float(rate)
        require(0 < days <= 3650 and isfinite(rate) and 0 <= rate <= 1e12,'Review duration or daily rate.')
        while day.weekday() >= 5:
            day += timedelta(days=1)
        start = day
        for _ in range(days-1):
            day += timedelta(days=3 if day.weekday()==4 else 1)
        rows.append((f'TASK-{n-1:04}',task,owner,str(start),str(day),days,rate,(f'F{n}*G{n}',days*rate)))
        day += timedelta(days=1)
    span = (date.fromisoformat(rows[-1][4])-date.fromisoformat(rows[1][3])).days + 1
    total = sum(r[7][1] for r in rows[1:])
    print('Labor',round(total,2),currency,'finish',rows[-1][4])
    ctx.gaps.append('Serial work, weekdays only. Holidays, taxes, contingency and infrastructure excluded.')
    return {'project-plan.xlsx':book({'WBS':rows,
            'Timeline_Gantt':[('Task','From','To','Working days','Relative timeline'), *(
                (r[1],r[3],r[4],r[5],
                 ' ' * int((date.fromisoformat(r[3])-date.fromisoformat(rows[1][3])).days * 44/span)
                 + '#' * max(1,round(((date.fromisoformat(r[4])-date.fromisoformat(r[3])).days+1)*44/span)))
                for r in rows[1:])],
            'Budget':[('Item',currency),('Labor',(f'SUM(WBS!H2:H{len(rows)})',total))],
            'Assumptions':[('Review',),*((v,) for v in ctx.gaps)]})}


if __name__ == '__main__':
    launch(__file__, 'working-day schedule and cost workbook', generate)
