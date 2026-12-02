"""t0 LAB-001 pilot. Motion and metrics come from the checked-out solver."""
from pathlib import Path
import sys
import numpy as np
from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from simulation import simulate, potential

config.frame_width = 8
config.frame_height = 8 * 16 / 9
config.background_color = "#121310"
INK = "#F3F0E8"
ATTR = "#78A9C8"
REP = "#E8A16A"
MUTED = "#C7C9C3"


class Lab001(Scene):
    def construct(self):
        t, r, e, p = simulate(0.002)
        t2, r2, e2, p2 = simulate(0.001)
        error = np.abs(e-e[0])/abs(e[0])
        error2 = np.abs(e2-e2[0])/abs(e2[0])
        reduction = 100*(1-error2.max()/error.max())
        assert np.max(p) < 1e-10 and np.max(p2) < 1e-10
        assert error2.max()/error.max() < 0.35

        def label(s, size=27, color=INK):
            return Text(s, font_size=size, color=color)
        def fit(mob, width=6.5):
            if mob.width > width:
                mob.scale_to_fit_width(width)
            return mob

        brand = label("t₀", 38).move_to([-3.0, 5.85, 0])
        lab = label("FOUNDATIONS / 001", 19, MUTED).move_to([1.55, 5.85, 0])
        footer = label("from scratch science", 19, MUTED).move_to([0,-5.65,0])
        hook = label("Can two particles stay together?", 36).move_to([0,4.75,0])
        fit(hook)
        clock = ValueTracker(0)
        scale = 2.6
        center = np.array([0., 2.65, 0.])
        distance = lambda: float(np.interp(clock.get_value(),t,r))
        left = always_redraw(lambda: Dot(center+LEFT*scale*distance()/2, radius=.19,color=INK))
        right = always_redraw(lambda: Dot(center+RIGHT*scale*distance()/2, radius=.19,color=INK))
        bond = always_redraw(lambda: DashedLine(left.get_center(),right.get_center(),color=MUTED,stroke_width=1.5))
        readout = always_redraw(lambda: VGroup(
            label("reduced distance",21,MUTED),
            DecimalNumber(distance(),num_decimal_places=4,font_size=32,color=INK)
        ).arrange(RIGHT,buff=.25).move_to([0,1.85,0]))
        self.add(brand,lab,footer,bond,left,right,readout)
        self.play(Write(hook))
        self.play(clock.animate.set_value(1),run_time=3,rate_func=linear)
        self.play(clock.animate.set_value(0),FadeOut(hook),run_time=.6)
        caption = label("Two competing terms",30).move_to([0,4.75,0])
        eq = fit(MathTex(r"U^*(r^*)=4[",r"(r^*)^{-12}",r"-",r"(r^*)^{-6}",r"]",font_size=42,color=INK)).move_to([0,.8,0])
        eq[1].set_color(REP); eq[3].set_color(ATTR)
        axes = Axes(x_range=[1,2.6,.4],y_range=[-4,4,2],x_length=6,y_length=3.0, tips=False,axis_config={"color":MUTED,"stroke_width":1.4}).move_to([0,-2.2,0])
        rep = axes.plot(lambda x:4*x**-12,x_range=[1,2.6],color=REP)
        att = axes.plot(lambda x:-4*x**-6,x_range=[1,2.6],color=ATTR)
        curve = axes.plot(lambda x:float(potential(x)),x_range=[1,2.6],color=INK)
        xy=VGroup(MathTex(r"r^*",color=MUTED,font_size=25).next_to(axes,RIGHT,buff=.1),MathTex(r"U^*",color=MUTED,font_size=25).next_to(axes,UP,buff=.1))
        minimum = Dot(axes.c2p(2**(1/6),-1),color=REP,radius=.065)
        mintext = MathTex(r"r^*_{eq}=2^{1/6}",font_size=29,color=INK).move_to([0,-4.25,0])
        self.play(Write(caption),Write(eq),Create(axes),FadeIn(xy))
        self.play(Create(rep),Create(att),run_time=2)
        self.play(Create(curve),FadeOut(rep),FadeOut(att),FadeIn(minimum),Write(mintext),run_time=3)
        self.play(FadeOut(axes),FadeOut(xy),FadeOut(curve),FadeOut(minimum),FadeOut(mintext),FadeOut(eq),Transform(caption,label("Derive the force",30).move_to(caption)),run_time=1)

        # Paper is a local algebra insert; the global canvas remains graphite.
        PAPER, PEN, RULE = "#F0EDE3", "#232B30", "#D1CEC2"
        paper = Rectangle(width=6.65,height=5.75,stroke_color="#B7B2A4",stroke_width=1.2,fill_color=PAPER,fill_opacity=1).move_to([0,-1.8,0])
        grid = VGroup(*[Line(paper.get_left()+UP*y,paper.get_right()+UP*y,color=RULE,stroke_width=.55) for y in np.arange(-2.6,2.7,.32)])
        margin = Line(paper.get_corner(UL)+RIGHT*.33,paper.get_corner(DL)+RIGHT*.33,color="#C78E80",stroke_width=1)
        page = VGroup(paper,grid,margin)
        note = Text("01 / ALGEBRA NOTES",font="DejaVu Sans Mono",font_size=18,color=PEN).move_to([-1.4,.65,0])
        def note_math(tex,y,size=34):
            return fit(MathTex(tex,font_size=size,color=PEN),5.65).move_to([.13,y,0])
        equations = [
            note_math(r"U(r)=4\varepsilon(\sigma^{12}r^{-12}-\sigma^6r^{-6})",-.02),
            note_math(r"F_r=-\frac{dU}{dr}",-.78),
            note_math(r"=-4\varepsilon[-12\sigma^{12}r^{-13}+6\sigma^6r^{-7}]",-1.65),
            note_math(r"=24\varepsilon(2\sigma^{12}r^{-13}-\sigma^6r^{-7})",-2.4),
            note_math(r"r^*=r/\sigma,\quad F_r^*=F_r\sigma/\varepsilon",-3.14),
            note_math(r"F_r^*=24[2(r^*)^{-13}-(r^*)^{-7}]",-3.94),
        ]
        self.play(FadeIn(page,shift=UP*.16),Write(note),run_time=.8)
        self.play(Write(equations[0]),run_time=1.4)
        for i,m in enumerate(equations[1:],1):
            # Keep all earlier rows visible as an auditable derivation.
            self.play(TransformMatchingTex(equations[i-1].copy(),m,transform_mismatches=True),run_time=1.8)
            self.wait(.5)
        answer_box=SurroundingRectangle(equations[-1],color="#387B9C",buff=.12,stroke_width=1.8)
        self.play(Create(answer_box)); self.wait(1.2)
        self.play(FadeOut(VGroup(page,note,*equations,answer_box)),Transform(caption,label("From force to motion",30).move_to(caption)),run_time=.8)

        # Second paper insert: the integrator is shown in its actual evaluation order.
        step_paper=Rectangle(width=6.65,height=3.1,stroke_width=1.2,stroke_color="#B7B2A4",fill_color=PAPER,fill_opacity=1).move_to([0,-.6,0])
        step_grid=VGroup(*[Line(step_paper.get_left()+UP*y,step_paper.get_right()+UP*y,color=RULE,stroke_width=.55) for y in np.arange(-1.3,1.4,.32)])
        steps=VGroup(step_paper,step_grid)
        xeq=note_math(r"x_{n+1}=x_n+v_n\Delta t+\frac12a_n\Delta t^2",.3,36)
        aeq=note_math(r"a_{n+1}=F(x_{n+1})/m",-.6,35)
        veq=note_math(r"v_{n+1}=v_n+\frac{\Delta t}{2}(a_n+a_{n+1})",-1.5,36)
        self.play(FadeIn(steps,shift=UP*.1))
        for m in (xeq,aeq,veq):
            self.play(Write(m),run_time=1.15)
        self.wait(.6)
        self.play(FadeOut(VGroup(steps,xeq,aeq,veq)),Transform(caption,label("Implement in Python",30).move_to(caption)),run_time=.7)

        # A reconstruction of the exact notebook cell, not a Colab screen capture.
        code_bg=RoundedRectangle(width=6.65,height=4.2,corner_radius=.12,stroke_width=1.2,stroke_color="#444B49",fill_color="#1B201F",fill_opacity=1).move_to([0,-1.4,0])
        code_header=Text("PYTHON / NOTEBOOK EXCERPT",font="DejaVu Sans Mono",font_size=17,color=MUTED).move_to([-.8,.42,0])
        code_src=[
            "x = x+dt*v+0.5*dt*dt*f",
            "fn = forces(x)",
            "v = v+0.5*dt*(f+fn)",
            "f = fn",
        ]
        code=VGroup(*[Text(line,font="DejaVu Sans Mono",font_size=24,color=INK,disable_ligatures=True,t2c={"forces":ATTR,"0.5":REP}) for line in code_src]).arrange(DOWN,aligned_edge=LEFT,buff=.27)
        fit(code,5.7).move_to([0,-.85,0])
        code.align_to(code_bg,LEFT).shift(RIGHT*.48)
        self.play(FadeIn(code_bg),FadeIn(code_header),run_time=.5)
        for line,source in zip(code,code_src):
            self.play(ShowIncreasingSubsets(line),run_time=max(.22,len(source)*.032),rate_func=linear)
        run_label=Text("RUN  /  reference solver",font="DejaVu Sans Mono",font_size=19,color=ATTR).move_to([0,-2.28,0])
        output=fit(MathTex(r"E_0="+f"{e[0]:.6f}",font_size=34,color=INK),5.6).move_to([0,-2.85,0])
        self.play(FadeIn(run_label),run_time=.3)
        self.play(Write(output),run_time=.8); self.wait(1.2)
        self.play(FadeOut(VGroup(code_bg,code_header,code,run_label,output)),Transform(caption,label("Run the numerical experiment",30).move_to(caption)),run_time=.7)
        ax=Axes(x_range=[0,10,2],y_range=[1,1.4,.1],x_length=6,y_length=3,tips=False,axis_config={"color":MUTED,"stroke_width":1.4}).move_to([0,-1.5,0])
        trace=VMobject(color=ATTR,stroke_width=2.5)
        trace.set_points_as_corners([ax.c2p(a,b) for a,b in zip(t[::5],r[::5])])
        marker=always_redraw(lambda:Dot(ax.c2p(clock.get_value(),distance()),radius=.065,color=REP))
        trace_label = label("Distance vs. reduced time",24,MUTED).move_to([0,-3.6,0])
        self.play(Create(ax),Write(trace_label),Create(trace))
        self.add(marker)
        self.play(clock.animate.set_value(10),run_time=10,rate_func=linear)
        self.play(FadeOut(ax),FadeOut(trace),FadeOut(marker),FadeOut(trace_label),Transform(caption,label("Check the energy error",30).move_to(caption)))
        values=VGroup(MathTex(r"\Delta t=0.002:\quad "+f"{100*error.max():.6f}"+r"\%",font_size=35,color=INK),MathTex(r"\Delta t=0.001:\quad "+f"{100*error2.max():.6f}"+r"\%",font_size=35,color=INK),VGroup(MathTex(f"{reduction:.2f}"+r"\%",font_size=42,color=ATTR),label("less maximum error",27,ATTR)).arrange(RIGHT,buff=.18)).arrange(DOWN,buff=.5).move_to([0,-.4,0])
        self.play(LaggedStart(*[Write(m) for m in values],lag_ratio=.5),run_time=4); self.wait(2)
        self.play(FadeOut(values),Transform(caption,label("Reproduce it yourself",32).move_to(caption)))
        cta=VGroup(label("github.com/tzero-lab/labs",27),label("Two isolated classical particles",22,MUTED),label("Reduced units • no empirical validation",19,MUTED)).arrange(DOWN,buff=.3).move_to([0,-.6,0])
        self.play(Write(cta)); self.wait(3)
