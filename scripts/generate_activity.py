"""Serpentine scan of the same daily commit counts as the dashboard."""
from generate_stats import svg, rect, text, history, A, G, C, V, M, SINCE, TODAY
from update_projects import snapshot


def draw(days, light=False, animate=True):
    bg, blank, ink = ("#f3f7fc","#dce5f3","#203759") if light else ("#0a152b","#203052",M)
    body = text(26,31,"DAILY COMMITS    /    "+str(SINCE)+"   →   "+str(TODAY),17,ink)
    coords = []
    offset = (SINCE.weekday()+1)%7
    for i, count in enumerate(days):
        col, row = divmod(i+offset, 7)
        x, y = 27+col*16, 51+row*16
        color = [blank, "#17baca", "#9570ed", "#20c98d"][min(3,count)]
        body += rect(x,y,13,13,color,3)
        coords.append((col, row if col%2==0 else -row, x+6, y+6))
    body += text(27,189,"1 commit",15,"#149bad") + text(138,189,"2 commits",15,"#9373dc") + text(259,189,"3+ commits",15,"#18ad80")
    if animate:
        points = [f"{x} {y}" for _,_,x,y in sorted(coords)]
        d = "M"+" ".join(points)+f" V171 H33 Z"
        body += f'<defs><path id="route" d="{d}"/></defs>'
        for i in reversed(range(10)):
            color = [C,V,G][i//4] if i else ink
            body += (f'<circle r="{6-i*.37}" fill="{color}"><animateMotion dur="36s" '
                     f'begin="-{36-i*.095}s" repeatCount="indefinite">'
                     '<mpath xmlns:xlink="http://www.w3.org/1999/xlink" xlink:href="#route"/></animateMotion></circle>')
    return svg("Public daily commits · Sunday first",body,210,bg)


def generate(projects):
    days = history(projects)[1]
    for name, light, move in [("dark",False,True),("light",True,True),("fallback",False,False)]:
        (A/f"snake-{name}.svg").write_text(draw(days,light,move))


if __name__ == "__main__":
    generate(snapshot()[0])

