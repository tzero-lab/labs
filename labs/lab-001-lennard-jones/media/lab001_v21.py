"""LAB-001 editorial candidate v2.1. All numerical evidence comes from simulation.py."""
from pathlib import Path
import sys, json
import numpy as np
from manim import *
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from simulation import simulate, potential, forces

config.frame_width=8
config.frame_height=8*16/9
config.background_color="#121310"
INK="#F3F0E8"; BLUE="#78A9C8"; ORANGE="#E8A16A"; MUTED="#C7C9C3"
PAPER="#F0EDE3"; PEN="#232B30"; RULE="#D1CEC2"

class Lab001V21(Scene):
    def construct(self):
        t,r,e,p=simulate(.002); t2,r2,e2,p2=simulate(.001)
        u=potential(r); k=e-u
        err=np.abs(e-e[0])/abs(e[0]); err2=np.abs(e2-e2[0])/abs(e2[0])
        reduction=100*(1-err2.max()/err.max())
        assert max(p)<1e-10 and max(p2)<1e-10 and err2.max()/err.max()<.35
        nb=json.loads((Path(__file__).resolve().parents[1]/"notebook.ipynb").read_text())
        cells=["".join(c["source"]) for c in nb["cells"] if c["cell_type"]=="code"]
        force_src=next(s for s in cells if s.startswith("def forces(x):")).split("\n\n")[0].splitlines()
        step_src=next(s for s in cells if s.startswith("x0 = np.array")).splitlines()
        step_src=[line for line in step_src if line.startswith(("f0 =","x1 =","f1 =","v1 ="))]
        assert len(step_src)==4

        def fit(m,w=6.85):
            if m.width>w: m.scale_to_fit_width(w)
            return m
        def text(s,size=30,color=INK):
            return fit(Text(s,font="DejaVu Sans",font_size=size,color=color))
        def math(s,size=42,color=INK,w=6.75):
            return fit(MathTex(s,font_size=size,color=color),w)
        def end_at(target):
            remain=target-self.renderer.time
            if remain>1/30: self.wait(remain)
            elif remain<-.09: raise RuntimeError(f"Beat exceeds {target}s: {self.renderer.time}")
        def paper(y,h):
            p=Rectangle(width=6.8,height=h,fill_color=PAPER,fill_opacity=1,stroke_color="#B7B2A4",stroke_width=1).move_to([0,y,0])
            lines=VGroup(*[Line(p.get_left()+UP*d,p.get_right()+UP*d,color=RULE,stroke_width=.55) for d in np.arange(-h/2+.25,h/2,.34)])
            margin=Line(p.get_corner(UL)+RIGHT*.28,p.get_corner(DL)+RIGHT*.28,color="#C78E80",stroke_width=1)
            return VGroup(p,lines,margin)
        def title(s):
            return text(s,36).move_to([0,4.85,0])
        def axes(xrange,yrange,y,h=2.4):
            return Axes(x_range=xrange,y_range=yrange,x_length=6.1,y_length=h,tips=False,axis_config={"color":"#858C86","stroke_width":1.3,"include_numbers":True,"font_size":20}).move_to([0,y,0])
        def trace(ax,xx,yy,color):
            return VMobject(color=color,stroke_width=2.4).set_points_as_corners([ax.c2p(float(a),float(b)) for a,b in zip(xx,yy)])
        def typed(lines,center,width=6.6,size=24):
            rows=VGroup(*[Text(s,font="DejaVu Sans Mono",font_size=size,disable_ligatures=True,color=INK,t2c={"def":BLUE,"return":BLUE,"forces":BLUE,"np.":BLUE,"0.5":ORANGE,".5":ORANGE}) for s in lines]).arrange(DOWN,aligned_edge=LEFT,buff=.17)
            fit(rows,width); rows.move_to(center); rows.align_to(np.array([-width/2,center[1],0]),LEFT)
            for row,s in zip(rows,lines):
                self.play(ShowIncreasingSubsets(row),run_time=max(.16,len(s)/42),rate_func=linear)
            return rows

        # Persistent workspace, physical positions reconstructed from symmetry.
        brand=text("t₀",36).move_to([-3.0,5.9,0])
        lab=text("LAB 001",19,MUTED).move_to([2.75,5.9,0])
        ruler=Line([-3.1,2.85,0],[3.1,2.85,0],color="#606762",stroke_width=1)
        ticks=VGroup(*[Line([-3.1+j*.31,2.79,0],[-3.1+j*.31,2.91,0],color="#606762",stroke_width=1) for j in range(21)])
        sep=ValueTracker(1.35); clock=ValueTracker(0)
        center=np.array([0.,2.85,0]); scale=3.45
        fr=lambda q:24*(2*q**-13-q**-7)
        # Engraved schematic particles; layers are illustrative, not electron densities.
        def particle(sign):
            rings=VGroup(*[Circle(radius=.34+j*.045,stroke_width=.7,stroke_color="#A8AAA0",stroke_opacity=.20-j*.04) for j in range(4)])
            body=Circle(radius=.31,stroke_color="#E4DFD0",stroke_width=1.4,fill_color="#626762",fill_opacity=1)
            shading=VGroup(*[Circle(radius=.275-j*.036,stroke_width=0,fill_color=interpolate_color(ManimColor("#858980"),ManimColor("#F3F0E8"),j/7),fill_opacity=1).shift(UL*(.018*j)) for j in range(7)])
            contours=VGroup(*[Arc(radius=rad,start_angle=PI*.99,angle=PI*.65,stroke_color="#333B38",stroke_width=.8,stroke_opacity=.45) for rad in (.23,.27)])
            highlight=Arc(radius=.265,start_angle=PI*.28,angle=PI*.47,stroke_color=INK,stroke_width=1.5,stroke_opacity=.75)
            group=VGroup(rings,body,shading,contours,highlight)
            group.move_to(center+RIGHT*sign*scale*sep.get_value()/2)
            group.add_updater(lambda m:m.move_to(center+RIGHT*sign*scale*sep.get_value()/2))
            return group
        a=particle(-1); b=particle(1)
        def vectors():
            f=fr(sep.get_value())
            if abs(f)<.015:return VGroup()
            # Compressed monotonic length scale, with exact force shown in the table.
            length=.92*(1-np.exp(-abs(f)/3.5))
            color=ORANGE if f>0 else BLUE
            return VGroup(*[Arrow(center+RIGHT*s*scale*sep.get_value()/2+UP*.59,center+RIGHT*(s*scale*sep.get_value()/2+s*np.sign(f)*length)+UP*.59,buff=0,stroke_width=3,max_tip_length_to_length_ratio=.28,color=color) for s in (-1,1)])
        arrows=always_redraw(vectors)
        measure=always_redraw(lambda:VGroup(Line(a.get_center()+DOWN*.55,b.get_center()+DOWN*.55,color=MUTED,stroke_width=1),Line(a.get_center()+DOWN*.49,a.get_center()+DOWN*.61,color=MUTED,stroke_width=1),Line(b.get_center()+DOWN*.49,b.get_center()+DOWN*.61,color=MUTED,stroke_width=1)))
        dist_label=math(r"r^*",30).move_to([-.55,2.03,0])
        dist_value=DecimalNumber(1.35,num_decimal_places=3,font_size=30,color=INK).move_to([.35,2.03,0])
        dist_value.add_updater(lambda m:m.set_value(sep.get_value()))
        self.add(brand,lab,ruler,ticks,a,b,arrows,measure,dist_label,dist_value)
        head=title("Can two particles stay together?")
        self.play(Write(head),run_time=.8)
        self.play(sep.animate.set_value(float(r[150])),run_time=1.4)
        self.play(sep.animate.set_value(1.35),run_time=1.2)
        end_at(6)

        # 6–18: one linked notebook figure. Controlled distance sweep, not time integration.
        self.play(Transform(head,title("Distance changes the force")),run_time=.45)
        note_page=paper(.78,1.5)
        eq=fit(MathTex(r"U^*=4[",r"(r^*)^{-12}",r"-",r"(r^*)^{-6}",r"]",font_size=43,color=PEN),5.95).move_to([.08,1.04,0])
        eq[1].set_color("#A45A2A"); eq[3].set_color("#2B6684")
        ann=VGroup(Text("short-range repulsion",font="DejaVu Serif",font_size=19,color="#A45A2A"),Text("attraction",font="DejaVu Serif",font_size=19,color="#2B6684")).arrange(RIGHT,buff=.6).move_to([.05,.47,0])
        def inkline(x1,x2,y,color):
            xx=np.linspace(x1,x2,25)
            return VMobject(color=color,stroke_width=1.9).set_points_as_corners([np.array([x,y+.012*np.sin(j*1.3),0]) for j,x in enumerate(xx)])
        notes_underline=VGroup(inkline(-2.9,-.15,.22,"#A45A2A"),inkline(.25,2.55,.22,"#2B6684"))
        self.play(FadeIn(note_page,shift=UP*.1),Write(eq),run_time=.85)
        self.play(Write(ann),Create(notes_underline),run_time=.6)
        # Full-width graph and full-width table, rather than tiny side-by-side panels.
        ax=axes([1,1.6,.2],[-1.5,.5,.5],-1.48,2.05)
        req=2**(1/6)
        xr=np.linspace(1,req,90); xa=np.linspace(req,1.6,190)
        rep=trace(ax,xr,potential(xr),ORANGE); att=trace(ax,xa,potential(xa),BLUE)
        eqpoint=Dot(ax.c2p(req,-1),radius=.065,color=INK)
        eqguide=DashedLine(ax.c2p(req,-1.5),ax.c2p(req,-1),color=MUTED,dash_length=.055,stroke_width=1)
        graphlabels=VGroup(math(r"U^*",27).move_to([-3.05,-.22,0]),math(r"r^*",27).move_to([3.17,-2.75,0]),math(r"r^*_{\rm eq}=2^{1/6}",25).move_to([-1.42,-2.87,0]))
        self.play(Create(ax),FadeIn(graphlabels),run_time=.8)
        self.play(Create(rep),Create(att),Create(eqguide),FadeIn(eqpoint),run_time=1.05)
        marker=always_redraw(lambda:VGroup(DashedLine(ax.c2p(sep.get_value(),-1.5),ax.c2p(sep.get_value(),float(potential(sep.get_value()))),stroke_width=1.2,dash_length=.045,color=MUTED),Dot(ax.c2p(sep.get_value(),float(potential(sep.get_value()))),radius=.095,color=ORANGE if fr(sep.get_value())>.015 else BLUE if fr(sep.get_value())<-.015 else INK)))
        self.add(marker)
        # Sample values recomputed from the checked-out solver; no fictional time steps.
        table_page=paper(-4.32,2.48)
        table_title=Text("DISTANCE SWEEP",font="DejaVu Sans Mono",font_size=18,color=PEN).move_to([-1.62,-3.29,0])
        cols=[-2.14,.04,2.18]
        headers=VGroup(*[math(v,29,PEN).move_to([x,-3.68,0]) for v,x in zip([r"r^*",r"U^*",r"F_r^*"],cols)])
        table_lines=VGroup(*[Line([-3.05,y,0],[3.1,y,0],color="#A9AAA0",stroke_width=.8) for y in (-3.92,-4.38,-4.84,-5.30)])
        cases=[1.35,req,1.05]; rows=[]; highlights=[]
        for i,q in enumerate(cases):
            energy=float(potential(q))
            force=float(forces(np.array([[q,0.],[0.,0.]]))[0,0])
            assert abs(force-fr(q))<1e-10
            if abs(force)<1e-12:force=0.
            y=-4.14-i*.46
            row=VGroup(*[Text(value,font="DejaVu Sans Mono",font_size=23,color=PEN).move_to([x,y,0]) for value,x in zip([f"{q:.3f}",f"{energy:.4f}",f"{force:+.3f}" if force else "0.000"],cols)])
            tint="#2B6684" if force<0 else "#A45A2A" if force>0 else "#687F67"
            row[2].set_color(tint)
            hi=Rectangle(width=6.14,height=.39,stroke_color=tint,stroke_width=1.1,fill_color=tint,fill_opacity=.10).move_to([.02,y,0])
            rows.append(row);highlights.append(hi)
        self.play(FadeIn(table_page),FadeIn(VGroup(table_title,headers,table_lines)),run_time=.55)
        self.play(Create(highlights[0]),Write(rows[0]),run_time=.6)
        self.play(sep.animate.set_value(req),run_time=1.5,rate_func=smooth)
        self.play(FadeOut(highlights[0]),Create(highlights[1]),Write(rows[1]),run_time=.65)
        self.play(sep.animate.set_value(1.05),run_time=1.45,rate_func=smooth)
        self.play(FadeOut(highlights[1]),Create(highlights[2]),Write(rows[2]),run_time=.65)
        # Return toward equilibrium, no claim of physical-time dynamics in this sweep.
        self.play(sep.animate.set_value(req),run_time=1.0,rate_func=smooth)
        end_at(18)

        # 18–34: algebra on a single ruled sheet, with space reclaimed for reduced units.
        self.play(FadeOut(VGroup(note_page,eq,ann,notes_underline,ax,rep,att,eqguide,eqpoint,graphlabels,marker,table_page,table_title,headers,table_lines,*rows,highlights[2])),Transform(head,title("From energy to force")),run_time=.6)
        page=paper(-1.65,6.4)
        note=Text("DERIVATION",font="DejaVu Sans Mono",font_size=18,color=PEN).move_to([-2.27,1.1,0])
        self.play(FadeIn(page,shift=UP*.15),Write(note),run_time=.55)
        # Split at valid TeX tokens so TransformMatchingTex can preserve the algebra.
        def algebra(parts,y,size=37,colors=None):
            m=fit(MathTex(*parts,font_size=size,color=PEN),5.97).move_to([.12,y,0])
            for j,color in (colors or {}).items():m[j].set_color(color)
            return m
        warm="#A45A2A"; cool="#2B6684"
        ms=[
            algebra([r"U(r)=",r"4\varepsilon",r"(",r"\sigma^{12}r^{-12}",r"-",r"\sigma^6r^{-6}",r")"],.43,38,{3:warm,5:cool}),
            algebra([r"F_r=",r"-\frac{dU}{dr}"],-.36,43),
            algebra([r"=-4\varepsilon",r"\frac{d}{dr}",r"(",r"\sigma^{12}r^{-12}",r"-",r"\sigma^6r^{-6}",r")"],-1.17,34,{3:warm,5:cool}),
            algebra([r"=-4\varepsilon",r"[",r"-12\sigma^{12}r^{-13}",r"+",r"6\sigma^6r^{-7}",r"]"],-2.77,35,{2:warm,4:cool}),
            algebra([r"F_r=",r"24\varepsilon",r"(",r"2\sigma^{12}r^{-13}",r"-",r"\sigma^6r^{-7}",r")"],-3.73,36,{3:warm,5:cool}),
        ]
        rule=algebra([r"\frac{d}{dr}r^n=",r"nr^{n-1}"],-1.97,29)
        rule[1].set_color(cool)
        self.play(Write(ms[0]),run_time=.95)
        self.play(Write(ms[1]),run_time=.9)
        self.play(TransformMatchingTex(ms[0].copy(),ms[2],transform_mismatches=True),run_time=1.2)
        self.play(Write(rule),run_time=.75)
        self.play(TransformMatchingTex(ms[2].copy(),ms[3],transform_mismatches=True),run_time=1.3)
        self.play(TransformMatchingTex(ms[3].copy(),ms[4],transform_mismatches=True),run_time=1.25)
        mark=inkline(-2.65,2.65,-4.10,cool)
        self.play(Create(mark),run_time=.4)
        self.wait(.4)
        self.play(FadeOut(VGroup(*ms[:4],rule,mark)),ms[4].animate.move_to([.12,.45,0]),run_time=.75)
        units=algebra([r"r^*=\frac r\sigma",r",\quad F_r^*=\frac{F_r\sigma}{\varepsilon}"],-.64,35)
        radial=algebra([r"F_r^*=",r"24",r"[",r"2(r^*)^{-13}",r"-",r"(r^*)^{-7}",r"]"],-1.72,38,{3:warm,5:cool})
        vec=algebra([r"\mathbf F_1^*=",r"F_r^*",r"\frac{\mathbf x_1^*-\mathbf x_2^*}{r^*}"],-2.72,36)
        final=algebra([r"\mathbf F_1^*=",r"24",r"[",r"2(r^*)^{-14}",r"-",r"(r^*)^{-8}",r"]",r"\mathbf d^*"],-3.73,35,{3:warm,5:cool})
        self.play(Write(units),run_time=.85)
        self.play(TransformMatchingTex(ms[4].copy(),radial,transform_mismatches=True),run_time=1.35)
        self.play(Write(vec),run_time=1.0)
        self.play(TransformMatchingTex(radial.copy(),final,transform_mismatches=True),run_time=1.35)
        dnote=algebra([r"\mathbf d^*=\mathbf x_1^*-\mathbf x_2^*",r",\quad \mathbf F_2^*=-\mathbf F_1^*"],-4.45,27)
        self.play(Write(dnote),run_time=.8)
        answer=SurroundingRectangle(final,color=cool,buff=.11,stroke_width=1.6)
        self.play(Create(answer),run_time=.4)
        # Keep the final equation visible through the transition into the literal notebook code.
        ms=[ms[4],units,radial,vec,final,dnote]
        end_at(34)

        # 34–48: real notebook source, reconstructed cell, actual computation.
        self.play(FadeOut(VGroup(page,note,*ms,answer)),Transform(head,title("Write the model")),run_time=.55)
        cell=RoundedRectangle(width=6.85,height=5.65,corner_radius=.08,fill_color="#1B201F",fill_opacity=1,stroke_color="#444B49",stroke_width=1.2).move_to([0,-1.65,0])
        hdr=text("Notebook excerpt",21,MUTED).move_to([-1.75,.88,0])
        self.play(FadeIn(cell),FadeIn(hdr),run_time=.45)
        code=typed(force_src,[0,-.7,0],6.2,23)
        r0=1.3; h=1e-5
        analytic=forces(np.array([[r0,0.],[0.,0.]]))[0,0]
        finite=float(-(potential(r0+h)-potential(r0-h))/(2*h))
        assert abs(analytic-finite)<5e-7
        out=VGroup(math(r"r^*=1.3",29),math(r"F_{\rm analytic}^*="+f"{analytic:.6f}",30,BLUE),math(r"F_{\rm FD}^*="+f"{finite:.6f}",30,BLUE)).arrange(DOWN,buff=.15).move_to([0,-3.45,0])
        self.play(FadeIn(out,shift=UP*.1),run_time=.6)
        end_at(42)
        self.play(FadeOut(VGroup(code,out)),run_time=.35)
        code2=typed(step_src,[0,-.7,0],6.2,24)
        result=math(r"\Delta t^*=0.002",35,BLUE).move_to([0,-3.1,0])
        self.play(Write(result),run_time=.65)
        end_at(48)

        # 48–60: one actual numerical update; no claim of native Excel capture.
        self.play(FadeOut(VGroup(cell,hdr,code2,result)),Transform(head,title("One numerical step")),run_time=.6)
        x0=np.array([[-.675,0.],[.675,0.]]); v0=np.zeros_like(x0); dt=.002
        f0=forces(x0); x1=x0+dt*v0+.5*dt*dt*f0; f1=forces(x1); v1=v0+.5*dt*(f0+f1)
        assert np.isclose(np.linalg.norm(x1[0]-x1[1]),r[1],rtol=0,atol=1e-13)
        pp=paper(-1.6,5.65)
        source=text("Numerical worksheet",22,PEN).move_to([-1.25,.86,0])
        self.play(FadeIn(pp),Write(source),run_time=.5)
        ee=[r"x_{n+1}=x_n+v_n\Delta t+\frac12a_n\Delta t^2",r"a_{n+1}=F(x_{n+1})/m",r"v_{n+1}=v_n+\frac{\Delta t}{2}(a_n+a_{n+1})"]
        vals=[r"x_{1,1}^*="+f"{x1[0,0]:.9f}",r"F_{1,1}^*="+f"{f1[0,0]:.9f}",r"v_{1,1}^*="+f"{v1[0,0]:.9f}"]
        parts=[]
        for i,(formula,value) in enumerate(zip(ee,vals)):
            y=.1-i*1.45
            m=math(formula,35,PEN,5.9).move_to([0,y,0]); v=math(value,34,"#387B9C").move_to([0,y-.53,0])
            self.play(Write(m),run_time=.85)
            box=SurroundingRectangle(v,color="#387B9C",buff=.1,stroke_width=1.3)
            self.play(FadeIn(v),Create(box),run_time=.65); parts.extend([m,v,box])
            if i<2:
                ar=Arrow([0,y-.84,0],[0,y-1.03,0],color="#387B9C",buff=0,stroke_width=2,max_tip_length_to_length_ratio=.4)
                self.play(Create(ar),run_time=.3); parts.append(ar)
        end_at(60)

        # 60–78: trajectory and energy synchronized to one clock.
        self.play(FadeOut(VGroup(pp,source,*parts)),Transform(head,title("Run the experiment")),run_time=.55)
        sep.add_updater(lambda m:m.set_value(float(np.interp(clock.get_value(),t,r))))
        axr=axes([0,10,2],[1,1.4,.1],.15,1.9)
        axu=axes([1,1.6,.2],[-1.2,0,.4],-2.1,1.65)
        axk=axes([0,10,2],[-1,.6,.4],-4.25,1.45)
        rr=trace(axr,t[::10],r[::10],INK)
        ppcurve=trace(axu,np.linspace(1,1.6,201),potential(np.linspace(1,1.6,201)),BLUE)
        kt=trace(axk,t[::10],k[::10],ORANGE); ut=trace(axk,t[::10],u[::10],BLUE)
        labels=VGroup(math(r"r^*(t^*)",26).move_to([-2.45,1.27,0]),math(r"U^*(r^*)",26).move_to([-2.4,-1.1,0]),math(r"K^*",26,ORANGE).move_to([-1.5,-3.24,0]),math(r"U^*",26,BLUE).move_to([-.6,-3.24,0]))
        mr=always_redraw(lambda:Dot(axr.c2p(clock.get_value(),sep.get_value()),radius=.07,color=ORANGE))
        mu=always_redraw(lambda:Dot(axu.c2p(sep.get_value(),float(potential(sep.get_value()))),radius=.07,color=ORANGE))
        mk=always_redraw(lambda:VGroup(Dot(axk.c2p(clock.get_value(),float(np.interp(clock.get_value(),t,k))),radius=.055,color=ORANGE),Dot(axk.c2p(clock.get_value(),float(np.interp(clock.get_value(),t,u))),radius=.055,color=BLUE)))
        self.play(Create(VGroup(axr,axu,axk)),FadeIn(labels),run_time=1)
        self.play(Create(rr),Create(ppcurve),Create(kt),Create(ut),run_time=1.25)
        self.add(mr,mu,mk)
        self.play(clock.animate.set_value(10),run_time=12,rate_func=linear)
        end_at(78)

        # 78–90: actual energy-error traces with common scale.
        sep.clear_updaters()
        self.play(FadeOut(VGroup(axr,axu,axk,rr,ppcurve,kt,ut,labels,mr,mu,mk)),Transform(head,title("Check the energy error")),run_time=.55)
        ea=axes([0,10,2],[0,.012,.004],-.2,3)
        e1=trace(ea,t[::2],100*err[::2],ORANGE); e2c=trace(ea,t2[::4],100*err2[::4],BLUE)
        et=math(r"100|E-E_0|/|E_0|\;(\%)",30).move_to([0,1.52,0])
        self.play(Create(ea),Write(et),run_time=.8)
        self.play(Create(e1),Create(e2c),run_time=1.2)
        v1=math(r"\Delta t^*=0.002:\ "+f"{100*err.max():.6f}"+r"\%",34,ORANGE).move_to([0,-2.25,0])
        v2=math(r"\Delta t^*=0.001:\ "+f"{100*err2.max():.6f}"+r"\%",34,BLUE).move_to([0,-2.95,0])
        self.play(Write(v1),Write(v2),run_time=.85)
        result=VGroup(math(f"{reduction:.1f}"+r"\%",48,BLUE),text("less maximum energy error",24)).arrange(DOWN,buff=.13).move_to([0,-4.05,0])
        self.play(FadeIn(result,shift=UP*.1),run_time=.7)
        end_at(87)
        self.play(FadeOut(VGroup(ea,e1,e2c,et,v1,v2,result)),Transform(head,title("Reproduce it yourself")),run_time=.5)
        cta=VGroup(text("github.com/tzero-lab/labs",30),text("Two isolated classical particles",22,MUTED),text("Reduced units",20,MUTED)).arrange(DOWN,buff=.3).move_to([0,-.7,0])
        self.play(Write(cta),run_time=.7)
        end_at(90)
