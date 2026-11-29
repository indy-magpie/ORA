# APAA reaction network, v0.7

```
python3 build_network.py    # writes the four CSVs
python3 qa_network.py       # integrity + evidence audit; exits 1 on failure
```

Four tables. `isomer_assignments.csv` was added in v0.2 because it is the join
key every cross-paper isomer comparison depends on and it is not derivable from
the other three.

## Source access
READ_DIRECTLY: Hansel et al. 2004, Evershed et al. 2008, Bondetti et al. 2021,
Matikainen et al. 2003, 1997 and 1988, Michael 1966 Parts I, II and III,
Hase, Hase and Anderegg 1978, Scharmann series Parts I-IV, Sagredos et al. 1971.
READ_VIA_CITING: Teeter 1958, Coenen 1967, Friedrich 1967, Scharmann Part V, Destaillats and Angers 2005,
Dobson and Sebedio 1999, Breu 2023, Varma 2002, Hase et al. 1978.

## What Parts II-IV and Sagredos 1971 changed (v0.7)

**Two v0.6 claims of this project are refuted by primary sources.**

1. The HCFA co-product **was sought and not found** (Eckert Part IV, 1969). v0.6
   said it had never been sought. Disproportionation of CFA into AFA plus the
   cyclohexane derivative does not occur; oxidative loss of HCFA was excluded.
   The Part I scheme is superseded by Part IV of the same series.
2. omega-Phenylalkanoic acids are **not APAA degradation products**. Eckert IV
   excluded that experimentally; they form by elimination of an alkane during
   aromatisation of the cyclohexadiene. Evershed 2008's reading is contradicted.

**The mechanism resolves.**

3. The APAA ring closure is a **polycentric Woodward-Hoffmann valence
   isomerisation**, argued against an ionic route across four defined triene
   geometries (Sagredos 1971). Bondetti's "electrocyclic" relabel is correct.
4. The **IMDA belongs to the bicyclic branch** (Eckert III; Matikainen 1997).
5. Isomer distribution is set by **triene geometry and position**: 96.5% of a
   single isomer from linolenic acid under mild alkali, broadening under harsh
   conditions by prototropic migration. This reconciles Scharmann's
   process-dominance with Evershed's precursor effect — both real, opposite ends
   of one variable, with archaeological cooking at the broadening end.

**The largest remaining problem.**

6. **Dienes do not cyclise under alkali.** At least three conjugated or
   conjugatable double bonds are required (Sagredos: 1% and 0.5% versus 65-75%).
   Yet Evershed 2008 and Bondetti 2021 both formed APAAs from C18:2 and C18:1,
   and C18:1 is the dominant UFA in most archaeological foodstuffs. The alkali
   route cannot be what operates in a cooking pot.

## What Scharmann 1969 Part I changed (v0.6)

The root of the chain. Five findings:

1. **Isomer distribution tracks the process, not the precursor.** Table 2 covers
   seven preparations from four starting materials. Verbatim: significant
   differences do not occur except for alkali-cyclised linseed FAME, and propyl,
   butyl and pentyl isomers are preferentially formed by all procedures
   *independent of starting material*. Alkali cyclisation drives propyl to nearly
   60%, and the conditions can push it further. Every archaeological isomer index
   assumes the opposite.
2. **The isomer range is n=0 to 11, all identified against synthetic standards.**
   Hansel 2004's steric limit above n=6 is contradicted at the root, 35 years
   earlier. NOTATION TRAP: Scharmann counts the terminal CH3 in n and uses
   n+m=11; Michael and Hansel use n+m=10. Scharmann n = Michael n + 1.
3. **Two isomers co-elute.** The hexyl/hexanoate and heptyl/pentanoate esters
   have identical retention times; Table 2 pools 6+7 and 8+10. A lettered peak
   is not always one compound.
4. **Aromatisation is a catalytic disproportionation** over Pt/C or Pd/C, giving
   AFA plus an obligate reduced co-product HCFA. Both the catalyst requirement
   and the co-product are dropped in the archaeological redrawing.
5. **The scheme is labelled "Vermutlicher Reaktionsverlauf"** — presumed reaction
   course. The diagram every later paper redraws was hypothetical at origin.

## The citation chain, traced end to end (v0.5)

```
Bondetti 2021 / Evershed 2008 / Hansel 2004
  -> Matikainen 2003            cited as the APAA mechanism
     but: main products are BICYCLIC; aromatics c. 12%; one APAA sentence, citing
  -> Hase, Hase & Anderegg 1978  cited for aromatisation
     but: not a heating experiment (industrial tall oil); could not assign chain
     lengths; ortho inferred from assumed mechanism; says "presumably", citing
  -> Scharmann, Eckert & Zeman, Fette Seifen Anstr. 71:118 (1969)
     IN GERMAN, UNREAD. The chain has still not terminated.
```

What Hase 1978 does add: the aromatisation mechanism is **named** for the first
time in the chain, as hydrogen transfer and **disproportionation** — one
cyclohexadiene donating hydrogen to another, so no external acceptor is needed.
That answers a question v0.4 left open. It remains asserted, not demonstrated.

What it does not support: every structural assignment. Hase states plainly that
it was "not possible here to assign chain lengths to the benzene substituents",
constraining only the alkyl chain to C1-C4. The n=0-6 series and the A-I
lettering derive from Michael 1966 II and Hansel 2004, not from this paper.

Third independent observation that bicyclics dominate: cyclopinolenic acids are
2.8-3.7% of Finnish tall oil fatty acids and over 90% of all cyclic acids
present, with the APAA a trace member of the remainder.

## What Michael 1966 and Matikainen 1997 changed (v0.4)
- **R019 reversed.** v0.3 recorded, following Hansel 2004, that the
  allylic-radical route gives no aromatics. Michael 1966 II/III obtained APAAs
  from neat methyl linoleate at 200 C for 200 h IN AIR, no alkali, no mineral,
  no catalyst, and proposed a radical mechanism ending in aromatisation.
  Hansel cites this paper for the APAA mass spectra while arguing against its
  mechanism.
- **The IMDA topology point is now sourced.** Matikainen 1997 states an IMDA
  needs 3-4 methylene groups between enophile and dienophile and gives bicyclic
  hexahydroindenes, while a FULLY conjugated triene cyclises to a monocyclic
  cyclohexadienoic structure that then aromatises to APAAs. Two distinct modes.
  Hansel Scheme 1 labels the arrow IMDA while drawing the cyclohexadiene.
- **The monocyclic intermediate has been observed.** Michael 1966 III isolated
  and characterised it: one ring, one double bond in the ring, 6-membered,
  vicinally disubstituted, n=2-5, m=5-8, n+m=10.
- **Aromatisation demonstrated, over Pd/C.** Michael 1966 III dehydrogenated the
  isolated monocyclic to a 1,2-disubstituted benzene. Second Pd stand-in for an
  arrow the archaeological scheme needs in a cooking pot.
- **Second yield:** c. 0.6% aromatic fraction from methyl linoleate (Michael II),
  against Evershed's c. 2% for a-C18:3 with potsherd.
- **Synthetic isomer anchors:** methyl 7-(2-pentylphenyl)heptanoate (= E) and
  methyl 8-(2-butylphenyl)octanoate (= F) were independently synthesised and
  matched. Methyl 11-(2-methylphenyl)undecanoate (= I) was synthesised and shown
  ABSENT from heated linoleate.
- **Double-bond randomisation** was invoked by Michael in 1966, 42 years before
  Evershed 2008 reached the same conclusion. Neither cites the other on it.

## What Matikainen 2003 changed (v0.3)
- Alkali isomerisation is a BENCH REACTION: NaOH/glycerol, 210 C, 2 h,
  re-methylation, then 270 C/17 h in decalin. Two operations with a workup
  between. Never shown to happen thermally in a ceramic.
- The MAIN products are BICYCLIC hexahydroindenoic esters (CL5, CL6), isolated
  and NMR-assigned. Aromatics are c. 12% of sp2 proton intensity. 53% overall
  yield, c. 50% cyclisation.
- Matikainen does NOT demonstrate APAA formation. Its one APAA sentence cites
  Hase, Hase and Anderegg 1978, JAOCS 55:407-411 — the true primary source,
  still unread, now the highest-value target in the corpus.
- IMDA topology: an IMDA of a chain-tethered triene gives a bicyclic product.
  Hansel and Evershed label the arrow IMDA but draw a monocyclic cyclohexadiene.
  Bondetti's "electrocyclic" relabelling fits the drawn structure and may be a
  correction, not the error recorded in v0.2. Project inference, not a sourced
  claim.

## Citation-drift note, resolved
Matikainen 2003 is titled "...an alkali isomerized methyl LINOLENOATE"
(Tetrahedron 59:567-573), and its abstract and experimental both say
linolenoate. But its own body text says "linoleate" twice. Evershed 2008's
reference list gives "linoleate, Tetrahedron Letters". So the substrate error in
the citing paper is present in the cited paper's own prose. The error originates
upstream of the citation, not in the act of citing.

## Corrections to v0.1
1. "C18:1 has no pathway" — WRONG. Evershed 2008 proposes desaturation during
   protracted heating. Added as R010/R011, still PROPOSED and never observed.
2. "no absolute yields anywhere" — WRONG for Evershed 2008 (c. 2% conversion of
   a-C18:3). True of Bondetti 2021 only.
3. "no structural assignment for the isomers" — LARGELY WRONG. Evershed 2008
   Fig. 4 assigns C to I to structures indexed by alkyl side-chain length.

## The isomer key
CH3(CH2)n-C6H4-(CH2)m-CO2H with n + m = 10. C=n6, D=n5, E=n4, F=n3, G=n2,
H=n1, I=n0. F and G are mechanistically anchored: the 1,5-shift branch closes a
ring across C9-C14 giving n=3 (F), the 1,7-shift branch across C10-C15 giving
n=2 (G). Hansel reports n>6 undetectable on steric grounds.

Bondetti's A-I is nine peaks on a different stationary phase. Alignment with
Evershed's C-I is NOT established.

## Six structural gaps
1. Aromatisation is unwitnessed; no hydrogen acceptor named.
2. No intermediate has ever been isolated; all six are inferred from endpoints.
3. The aerobic contradiction between Evershed 2008 and Bondetti 2021 is real.
4. The allylic-radical mechanism is used to opposite ends by Hansel and Bondetti.
5. Letter alignment across papers is unresolved.
6. Alkali isomerisation in a ceramic is inferred, not demonstrated.

## Citation drift found
Evershed 2008's reference list gives Matikainen 2003 as "...cyclisation
reactions of isomerised methyl LINOLEATE, Tetrahedron LETTERS". Hansel 2004 and
Bondetti 2021 both give methyl LINOLENOATE, Tetrahedron. Same volume and pages.
Linoleate is C18:2, linolenoate is C18:3 — this changes which substrate the
foundational mechanistic study used. Reading Matikainen directly settles it.
