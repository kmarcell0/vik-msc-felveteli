# Macros for the exercise files

All of these are loaded by `felveteli.sty`. Copy an example and change it. Every `latex` block here is compiled by
`scripts/check.sh --macros` (images in `build/check/macros/`), so an example that is shown here works.
They also work inside `megoldas`. Put question figures in `\begin{abra} ... \end{abra}`.

Rules of thumb: coordinates and tick positions use a decimal **point** (`0.5`), printed text a decimal comma. Lists are
separated by commas, so wrap an item that contains a comma in braces. Colours: `fo` (blue), `jo` (green), `baj` (red), `szurke` (grey).

## Structure
| Macro | Use |
|---|---|
| `\resz{i}` | sub-question heading (i) |
| | a stem of one or two lines stays with the figure or part (1) after it, a question with its options; nothing to add by hand |
| `\begin{tasks}(4) \task ... \end{tasks}` | options a), b), ... in 4 columns |
| `\begin{jelolesek} $U$ & leírás & $[\unit{V}]$\\ ... \end{jelolesek}` | symbols of the solution; long descriptions wrap |
| `\lepes{1. Cím.}` | step heading, runs into the text |
| `\csapda{...}` `\kulcshiba{...}` | typical trap; wrong official key |
| `\pont{x,y}` | junction dot in a TikZ picture |
| `nyil`, `felirat` | TikZ styles: arrow, small label |

## Karnaugh maps: `\kmap`, `\kmaph`, `\kmapx`, `\hurok`
`\kmap[loops]{F}{16 values}`: four variables, values row by row as printed (rows AB = 00 01 11 10, columns CD = 00 01 11 10).
`\kmaph[loops]{F}{8 values}`: three variables, rows A, columns BC.
`\hurok[style]{rows}{columns}`: loop, counted from 1. `4-1` wraps around the edge.
```latex
\begin{tasks}(3)
\task \kmap{F}{0,1,0,1,1,1,1,0,--,--,--,--,1,0,--,--}
\task \kmap[\hurok{1-2}{2-3}\hurok[baj]{4-1}{4-1}\hurok[jo,dashed]{3}{1-4}]{F}{1,1,1,1,0,1,1,0,1,1,1,1,1,0,0,1}
\task \kmaph[\hurok{1-2}{2-3}\hurok[jo]{2}{4-1}]{F}{0,1,1,0,1,1,1,1}
\end{tasks}
```
Empty map: 16 empty values, `\kmap{F}{,,,,,,,,,,,,,,,}`. Any other size or variable order: `\kmapx[keys]{F}{values}`. The bars are `name/first/last`.
```latex
\kmapx[sor=4,oszlop=2,fent={C/2/2},lent={},bal={A/3/4},jobb={B/2/3},rajz={\hurok{2-3}{1-2}}]{F}{0,1,1,1,1,1,0,0}
\qquad\kmap{f_1}{,,,,,,,,,,,,,,,}
```

## State tables: `allapottabla`
Argument: number of columns after the first. End each row with `\\\hline`, except the last one. `\stabil{A}` marks a stable state.
```latex
\begin{allapottabla}{4}
$y\backslash DC$ & 00 & 01 & 11 & 10\\\hline
A & \stabil{A},0 & \stabil{A},0 & \stabil{A},0 & B,0\\\hline
B & A,0 & --,-- & C,-- & \stabil{B},0
\end{allapottabla}
```
Arrows between cells: name them with `\cella{name}{text}`, then `\nyilcella[style]{from}{to}` after the table.
```latex
\begin{allapottabla}{4}
$y\backslash x_1x_2$ & 00 & 01 & 11 & 10\\\hline
A & \stabil{A},0 & B,0 & \cella{a}{\stabil{A},0} & \cella{b}{B,0}\\\hline
B & D,0 & \cella{c}{\stabil{B},0} & C,0 & \stabil{B},0
\end{allapottabla}\nyilcella{a}{b}\nyilcella[jo]{a}{c}
```

## Truth and flip-flop tables: `igazsagtabla`
Argument: column specification. Put `\hline` after the header.
```latex
\begin{igazsagtabla}{cc|c}
$J$ & $K$ & $Q^{n+1}$\\\hline
0 & 0 & $Q^{n}$\\
0 & 1 & 0\\
1 & 0 & 1\\
1 & 1 & $\overline{Q}^{\,n}$
\end{igazsagtabla}
\qquad
\begin{igazsagtabla}{c|cc|cc|c|c}
$Q^{n}\to Q^{n+1}$ & $J$ & $K$ & $S$ & $R$ & $D$ & $T$\\\hline
$0\to0$ & 0 & -- & 0 & -- & 0 & 0\\
$0\to1$ & 1 & -- & 1 & 0 & 1 & 1\\
$1\to0$ & -- & 1 & 0 & 1 & 0 & 1\\
$1\to1$ & -- & 0 & -- & 0 & 1 & 0
\end{igazsagtabla}
```

## Yes/no tables: `igennem`
In the question leave out the option. In the solution `\sor[i]` or `\sor[n]` ticks the right box. Other headings: `\begin{igennem}[igaz/hamis]`.
Single boxes: `\negyzet`, `\negyzetx`.
```latex
\begin{igennem}
\sor{Funkcionális hazárd}
\sor[i]{Statikus hazárd}
\sor[n]{Lényeges hazárd}
\end{igennem}
```

## Logic gates: `\kapu[keys]{type}{name}{x,y}{number of inputs}`
Types: `and nand or nor xor xnor not buf`. Pins: `(name-1)`, `(name-2)` ... from the top, output `(name-o)`. The position is the centre.
Keys: `negbe={1,3}` inverted inputs, `jel=...` other symbol, `osztas` pin pitch (0.4 cm), `szel` width, `csonk` lead length.
The papers draw most gates with American shapes: translate them to these boxes.
```latex
\begin{tikzpicture}
\kapu{nor}{G1}{2.2,1.2}{2}
\kapu{not}{G2}{.9,-.6}{1}
\kapu{nor}{G3}{2.2,-.8}{2}
\kapu{nor}{G4}{4.3,.2}{3}
\draw (-.3,1.4) node[left]{$A$} -- (G1-1);
\draw (-.3,1) node[left]{$B$} -- (G1-2) (1,1) |- (G4-2);
\pont{1,1}
\draw (-.3,-.6) node[left]{$C$} -- (G2-1) (G2-o) -- (G3-1);
\draw (-.3,-1) node[left]{$D$} -- (G3-2);
\draw (G1-o) -| (3.4,.8) |- (G4-1) (G3-o) -| (3.4,-.4) |- (G4-3) (G4-o) -- +(.3,0) node[right]{$F$};
\end{tikzpicture}
\qquad
\begin{tikzpicture}
\kapu[negbe={1,3}]{and}{A}{0,0}{3}\kapu{xor}{B}{1.8,0}{2}\kapu{xnor}{C}{3.6,0}{2}\kapu{buf}{D}{5.4,0}{1}
\end{tikzpicture}
```

## Flip-flops and MSI blocks: `\blokk[keys]{name}{x,y}{left pins}{right pins}`
A pin is `id` or `id=label`; it is drawn on the block and wires connect to `(name-id)`. A leading `!` draws an inversion bubble,
a leading `>` a clock wedge, a lone `-` leaves a gap. Use a plain id (letters and digits) and put slashes and formulas in the label.
Keys: `cim` title, `szel` width in cm (1.8), `mag` minimum height in cm, `osztas` pin pitch (0.45), `csonk` lead length (0.3), `fent={...}`, `lent={...}` pins on the
top and bottom edge. The position is the centre.
```latex
\begin{tikzpicture}
\blokk{F1}{0,0}{J=$J_1$,>C=$C_1$,K=$K_1$}{Q=$Q_1$,-,Qn=$\overline{Q}_1$}
\blokk{F2}{5,0}{J=$J_2$,>C=$C_2$,K=$K_2$}{Q=$Q_2$,-,Qn=$\overline{Q}_2$}
\kapu{and}{G}{2.5,.65}{2}
\draw (F1-Q) -- (G-2) (G-o) -| (3.5,.45) -- (F2-J) (3.5,.45) |- (F2-K);
\pont{3.5,.45}
\draw (F1-J) -- (-2.2,.45) node[left]{$X$} (-1.7,.45) |- (F1-K) (-1.7,.45) |- (G-1);
\pont{-1.7,.45}
\draw (-2.2,-1.2) node[left]{Órajel} -| (-1.4,0) -- (F1-C) (-1.4,-1.2) -| (3.2,0) -- (F2-C);
\pont{-1.4,-1.2}
\draw (1.4,.45) -- (1.4,1.5) node[above]{$Z_1$} (F2-Q) -- (6.6,.45) -- (6.6,1.5) node[above]{$Z_2$};
\pont{1.4,.45}
\end{tikzpicture}
```
```latex
\begin{tikzpicture}
\blokk[cim=CTR 4]{U}{0,0}{A=$A\,(2^0)$,B,C,D,LD=/LD,CL=/CL,EN,>CLK}{QA,QB,QC,QD,-,RCO}
\kapu{not}{I}{2.2,0 |- U-QD}{1}
\foreach \p/\v in {A/0,B/0,C/0,D/1,CL/1,EN/1}{\node[left,felirat] at (U-\p){\v};}
\draw (U-QD) -- (I-1) (I-o) -- ++(.2,0) |- (0,2.4) -| (-1.7,0 |- U-LD) -- (U-LD);
\node[left,felirat] at (U-CLK){CLK};
\end{tikzpicture}
\quad
\begin{tikzpicture}
\blokk[cim=MUX,lent={S1=$S_1$,S0=$S_0$},mag=3]{M}{0,0}{D0=$D_0$,D1=$D_1$,D2=$D_2$,D3=$D_3$}{Y,!W=$\overline{Y}$}
\end{tikzpicture}
\quad
\begin{tikzpicture}
\blokk[cim={4 bites\\teljesösszeadó},mag=4.6,szel=2.4]{S}{0,0}{A0,A1,A2,A3,B0,B1,B2,B3,Cin=$C_{\mathrm{in}}$}{-,S0,S1,S2,S3,-,-,Cout=$C_{\mathrm{out}}$}
\end{tikzpicture}
```

## State graphs: styles `allapot`, `atmenet`, `hurokbal`, `hurokjobb`
```latex
\begin{tikzpicture}
\node[allapot](a) at (0,0){0};\node[allapot](b) at (2,0){1};
\draw[atmenet] (a) to[bend left=30] node[above]{1--} (b);
\draw[atmenet] (b) to[bend left=30] node[below]{--1} (a);
\draw[atmenet] (a) to[hurokbal] node[left]{0--} (a);
\draw[atmenet] (b) to[hurokjobb] node[right]{--0} (b);
\end{tikzpicture}
```

## Timing diagrams: `idodiagram`
`\jelalak[style]{label}{characters}`: one character per time unit. `0` `1` level, `.` same as before, `x` undefined (hatched),
`z` high impedance, `-` nothing. `\jelures{label}{length}` is an empty row to fill in, `\busz{label}{length/value,...}` a bus.
Keys: `racs={1,3,...,13}` vertical lines (e.g. at the rising edges), `egyseg=5mm` unit width, `sormag=5mm` row height, `betu=\footnotesize`.
```latex
\begin{idodiagram}[racs={1,3,...,13}]
\jelalak{órajel}{01010101010101}
\jelalak{$x$}{00000.11111111}
\jelures{$Z_1$}{14}
\jelalak[jo]{$Z_2$}{xx0....1.0.1..}
\busz{$D$}{6/55h,8/AAh}
\end{idodiagram}
```
Four diagrams side by side as options (a picture that is too wide drops below its letter: reduce `egyseg` or use fewer columns):
```latex
\begin{tasks}(4)
\task \begin{idodiagram}[egyseg=2.4mm,sormag=4mm,betu=\scriptsize,racs={1,3,5,7}]\jelalak{órajel}{01010101}\jelalak{$x$}{00111111}\jelalak{$Z_1$}{00011000}\end{idodiagram}
\task \begin{idodiagram}[egyseg=2.4mm,sormag=4mm,betu=\scriptsize,racs={1,3,5,7}]\jelalak{órajel}{01010101}\jelalak{$x$}{00111111}\jelalak{$Z_1$}{01111000}\end{idodiagram}
\task \begin{idodiagram}[egyseg=2.4mm,sormag=4mm,betu=\scriptsize,racs={1,3,5,7}]\jelalak{órajel}{01010101}\jelalak{$x$}{00111111}\jelalak{$Z_1$}{00000110}\end{idodiagram}
\task \begin{idodiagram}[egyseg=2.4mm,sormag=4mm,betu=\scriptsize,racs={1,3,5,7}]\jelalak{órajel}{01010101}\jelalak{$x$}{00111111}\jelalak{$Z_1$}{00011110}\end{idodiagram}
\end{tasks}
```

## 8085 assembly: `asm`, `\utas[label]{instruction}{comment}`
No verbatim is needed. The comment may be empty; the semicolon is added. In running text use `\texttt{ORA M}`. Type `\#`, `\_`, `\%`, `\&`.
```latex
\begin{asm}
\utas{LXI H, 8000h}{LXI rp,n16:\quad rp := n16}
\utas{MVI B, 0Ah}{MVI r,n8:\quad r := n8}
\utas[ciklus:]{ORA M}{ORA M:\quad A := A OR [HL]}
\utas{INX H}{}
\utas{DCR B}{}
\utas{JNZ ciklus}{ugrás, ha Z = 0}
\end{asm}
```

## Transistors and op-amps (circuitikz)
Use `nigfete` (enhancement NMOS), `pigfete`, `nigfetd` (depletion), `npn`, `pnp`, `op amp`, `D`, `zD`, `R`, `C`, `L`, `sV` (AC source), `V` (DC source), `I`.
The sizes are set in the style; do not rescale single parts. Anchors: `.G .D .S`, `.B .C .E`, `.+ .- .out .up .down`.
`op amp` has the inverting input on top; add `noinv input up` to swap them. Mirror a transistor with `xscale=-1`.
Capacitors joined to the ground: end the wire with `node[ground]{}`. Voltage arrows: `\draw[nyil]`, pointing the same way as in the paper.
```latex
\begin{circuitikz}[scale=.9,transform shape]
\node[op amp](O) at (0,0){};
\draw (O.-) -- ++(-.3,0) coordinate(m) to[R,l_=$R_1$,-o] ++(-2,0) node[left]{$u_{\mathrm{be}}$};
\draw (m) -- ++(0,1.1) coordinate(f) to[R,l=$R_2$] (f -| O.out) -- (O.out) to[short,*-o] ++(.8,0) node[right]{$u_{\mathrm{ki}}$};
\pont{m}
\draw (O.+) -- ++(-.3,0) node[ground]{};
\end{circuitikz}
\qquad
\begin{circuitikz}[scale=.9,transform shape]
\node[npn](T) at (0,0){};
\draw (T.C) to[R,l_=$R_{\mathrm{C}}$,-o] ++(0,1.8) node[right=2pt]{$+U_{\mathrm{t}}$};
\draw (T.C) to[short,*-o] ++(1,0) node[right]{$u_{\mathrm{ki}}$};
\draw (T.E) to[R,l=$R_{\mathrm{E}}$] ++(0,-1.8) node[ground]{};
\draw (T.E) to[short,*-] ++(1.2,0) to[C,l=$C_{\mathrm{E}}$] ++(0,-1.8) node[ground]{};
\draw (T.B) to[C,l_=$C_1$] ++(-1.8,0) coordinate(g) to[sV] ++(0,-1.8) node[ground]{};
\draw[nyil] ($(g)+(-.6,-.4)$) -- ++(0,-1) node[midway,left]{$u_{\mathrm{g}}$};
\end{circuitikz}
```
```latex
\begin{circuitikz}[scale=.9,transform shape]
\node[nigfete](A) at (0,0){};\node[pigfete](B) at (2,0){};\node[nigfetd](C) at (4,0){};\node[pnp](D) at (6,0){};\node[npn,xscale=-1](E) at (8,0){};
\node[op amp,noinv input up](F) at (10.3,0){};
\draw (12.2,.8) to[zD,l=$U_{\mathrm{Z}}$] (12.2,-.8) (13.5,.8) to[L,l=$L$] (13.5,-.8);
\end{circuitikz}
```

## Pole-zero maps: `\polzer[keys]{poles}{zeros}`
Items are `re/im` or `re/im/label`. Keys: `kor` unit circle, `xmin xmax ymin ymax`, `egyseg=7mm`, `xt={...}` `yt={...}` ticks, `xcim ycim` axis labels, `rajz={extra TikZ}`.
Tick labels stay below (left of) the axis and clear of the marks. With `kor` the labels of −1 and 1 stand outside the circle. End extra dashed lines before a `yt` label.
```latex
\polzer[xt={-2,-1},yt={-2,2}]{-2/2,-2/-2}{0.5/0}\qquad
\polzer[kor,egyseg=14mm,xmin=-1.4,xmax=1.5,ymin=-1.3,ymax=1.4,xt={0.5}]{0.5/0.5,0.5/-0.5}{0/0/{($2\times$)}}
```

## Signals on axes: `tengely`, `\utem`
Same keys as `\polzer`, plus `yegyseg` for a different vertical unit. `\utem[style]{k/value,...}` draws a discrete-time signal.
```latex
\begin{tengely}[xmin=-1.5,xmax=5,ymin=-0.3,ymax=1.6,xt={1,2,3,4},yt={1},yegyseg=12mm,xcim=$k$,ycim={$h[k]$}]
\utem{-1/0,0/1,1/0.5,2/0.25,3/0.125,4/0.0625}
\end{tengely}\qquad
\begin{tengely}[xmin=-0.5,xmax=5,ymin=-0.3,ymax=1.6,xt={1,2,3,4},yt={1},yegyseg=12mm,xcim={$t\ [\unit{s}]$},ycim={$u_C(t)$}]
\draw[fo,line width=1.2pt] plot[domain=0:4.6,samples=60] (\x,{1-exp(-\x)});
\draw[densely dashed,szurke] (0,1) -- (4.6,1);
\end{tengely}
```

## Signal-flow networks and block diagrams (node styles)
`forrasjel` source, `nyelojel` sink (the line arrives at its flat side), `osszegzo` adder, `erosito=0` gain (triangle), `kesleltet=0` delay, `integrator`, `doboz` transfer-function box.
End each node with `{}`. The number is the direction of the signal: `0` right, `90` up, `180` left, `270` down. Write the gain as a label. Arrows: `jelnyil`.
```latex
\begin{tikzpicture}[x=1cm,y=1cm]
\node[forrasjel,label=below:{$u[k]$}](u) at (0,0){};
\node[osszegzo](s1) at (1,0){};\node[osszegzo](s2) at (5,0){};
\node[nyelojel,label=below:{$y[k]$}](y) at (6,0){};
\node[erosito,label=below:$4$](k4) at (4,0){};
\node[kesleltet=270](T) at (3,-1){};
\node[erosito=180,label=above:{$-0{,}5$}](a) at (2,-2){};
\node[erosito,label=above:$6$](b) at (4,-2){};
\draw[jelnyil] (u) -- (s1);\draw (s1) -- (k4);\draw[jelnyil] (k4) -- (s2);\draw[jelnyil] (s2) -- (y);
\draw (3,0) -- (T) -- (3,-2) -- (a) (3,-2) -- (b);
\draw[jelnyil] (a) -| (s1);\draw[jelnyil] (b) -| (s2);
\pont{3,0}\pont{3,-2}
\end{tikzpicture}
\quad
\begin{tikzpicture}[x=1cm,y=1cm]
\node[osszegzo](s) at (0,0){};\node[doboz](C) at (1.5,0){$C(s)$};\node[doboz](P) at (3.4,0){$\dfrac{1}{s+2}$};\node[integrator](I) at (4.8,0){};
\draw[jelnyil] (-1,0) node[left]{$r$} -- (s);\draw[jelnyil] (s) -- node[above]{$e$} (C);\draw[jelnyil] (C) -- (P);\draw[jelnyil] (P) -- (I);
\draw[jelnyil] (I) -- (6.2,0) node[right]{$y$};
\draw[jelnyil] (5.6,0) -- (5.6,-1) -| (s) node[pos=.95,left]{$-$};\pont{5.6,0}
\end{tikzpicture}
```

## Bode plots: `\bode`, `bodeabra`
`\bode{path}{tick positions}`: small sketch without scales, for option rows. `bodeabra` has scales: arguments first decade, last decade,
lowest and highest dB; coordinates are `(decade, dB)`, so 200 rad/s is `2.301`. The style `asz` is the asymptote. Keys: `dekad=18mm` width of a decade,
`lepes=20` dB step, `mag=6mm` height of a step, `xcim`, `ycim`. For a phase plot use degrees and `lepes=45`.
```latex
\bode{(.2,.6)--(1.7,.6)--(3.3,-1)}{1.7}\quad
\begin{bodeabra}[dekad=12mm]{0}{4}{-20}{40}
\draw[asz] (0,20) -- (1,20) -- (2,40) -- (4,0);
\end{bodeabra}\quad
\begin{bodeabra}[dekad=8mm,lepes=45,ycim={$\varphi\ [{}^\circ]$}]{-1}{3}{-90}{0}
\draw[asz] (-1,0) -- (0,0) -- (2,-90) -- (3,-90);
\end{bodeabra}
```

## Units
`\qty{3,5}{\kilo\ohm}`, `\qty{10}{V}`, `\unit{rad/s}`. Extra units: `\Ft \var \ev \ppm`.
