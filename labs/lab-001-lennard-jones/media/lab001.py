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
        def formula(*parts, size=39):
            return MathTex(*parts, font_size=size, color=INK).scale_to_fit_width(min(6.5, MathTex(*parts, font_size=size).width))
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
        axes = Axes(x_range=[1,2.6,.4],y_range=[-1.2,1.2,.6],x_length=6,y_length=3.0, tips=False,axis_config={"color":MUTED,"stroke_width":1.4}).move_to([0,-2.2,0])
        rep = axes.plot(lambda x:4*x**-12,x_range=[1.12,2.6],color=REP)
        att = axes.plot(lambda x:-4*x**-6,x_range=[1.23,2.6],color=ATTR)
        curve = axes.plot(lambda x:float(potential(x)),x_range=[1,2.6],color=INK)
        xy=VGroup(MathTex(r"r^*",color=MUTED,font_size=25).next_to(axes,RIGHT,buff=.1),MathTex(r"U^*",color=MUTED,font_size=25).next_to(axes,UP,buff=.1))
        minimum = Dot(axes.c2p(2**(1/6),-1),color=REP,radius=.065)
        mintext = MathTex(r"r^*_{eq}=2^{1/6}",font_size=29,color=INK).move_to([0,-4.25,0])
        self.play(Write(caption),Write(eq),Create(axes),FadeIn(xy))
        self.play(Create(rep),Create(att),run_time=2)
        self.play(Create(curve),FadeOut(rep),FadeOut(att),FadeIn(minimum),Write(mintext),run_time=3)
        self.play(FadeOut(axes),FadeOut(xy),FadeOut(curve),FadeOut(minimum),FadeOut(mintext),Transform(caption,label("From energy to force",30).move_to(caption)),run_time=1)
        deriv = MathTex(r"F_r^*=-\frac{dU^*}{dr^*}",font_size=43,color=INK).move_to([0,-.45,0])
        expanded = fit(MathTex(r"F_r^*=-4[-12(r^*)^{-13}+6(r^*)^{-7}]",font_size=37,color=INK)).move_to(deriv)
        final = fit(MathTex(r"F_r^*=24[2(r^*)^{-13}-(r^*)^{-7}]",font_size=39,color=INK)).move_to(deriv)
        self.play(Write(deriv)); self.play(TransformMatchingTex(deriv,expanded),run_time=2); self.play(TransformMatchingTex(expanded,final),run_time=2); self.wait(1)
        self.play(FadeOut(eq),FadeOut(final),Transform(caption,label("From force to motion",30).move_to(caption)))
        xeq=fit(MathTex(r"x_{n+1}=x_n+v_n h+\frac12 a_n h^2",font_size=38,color=INK)).move_to([0,.75,0])
        veq=fit(MathTex(r"v_{n+1}=v_n+\frac h2(a_n+a_{n+1})",font_size=38,color=INK)).move_to([0,-.35,0])
        code=VGroup(label("x = x + dt*v + 0.5*dt*dt*f",22),label("fn = forces(x)",22),label("v = v + 0.5*dt*(f + fn)",22)).arrange(DOWN,aligned_edge=LEFT,buff=.22).move_to([0,-2.3,0])
        self.play(Write(xeq)); self.play(Write(veq)); self.play(FadeIn(code,shift=UP*.1)); self.wait(3)
        self.play(FadeOut(xeq),FadeOut(veq),FadeOut(code),Transform(caption,label("Run the numerical experiment",30).move_to(caption)))
        ax=Axes(x_range=[0,10,2],y_range=[1,1.4,.1],x_length=6,y_length=3,tips=False,axis_config={"color":MUTED,"stroke_width":1.4}).move_to([0,-1.5,0])
        trace=VMobject(color=ATTR,stroke_width=2.5)
        trace.set_points_as_corners([ax.c2p(a,b) for a,b in zip(t[::5],r[::5])])
        marker=always_redraw(lambda:Dot(ax.c2p(clock.get_value(),distance()),radius=.065,color=REP))
        self.play(Create(ax),Write(label("Distance vs. reduced time",24,MUTED).move_to([0,-3.6,0])))
        self.add(marker)
        self.play(clock.animate.set_value(10),Create(trace),run_time=10,rate_func=linear)
        self.play(FadeOut(ax),FadeOut(trace),FadeOut(marker),Transform(caption,label("Check the energy error",30).move_to(caption)))
        values=VGroup(label(f"dt = 0.002    {100*error.max():.6f}%",31),label(f"dt = 0.001    {100*error2.max():.6f}%",31),label(f"{reduction:.2f}% less maximum error",35,ATTR)).arrange(DOWN,buff=.5).move_to([0,-.4,0])
        self.play(LaggedStart(*[Write(m) for m in values],lag_ratio=.5),run_time=4); self.wait(2)
        self.play(FadeOut(values),Transform(caption,label("Reproduce it yourself",32).move_to(caption)))
        cta=VGroup(label("github.com/tzero-lab/labs",27),label("Two isolated classical particles",22,MUTED),label("Reduced units • no empirical validation",19,MUTED)).arrange(DOWN,buff=.3).move_to([0,-.6,0])
        self.play(Write(cta)); self.wait(3)
