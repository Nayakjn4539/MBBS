---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Cardiac Glycosides
up: 582
---

# Angiotensin receptor neprilysin inhibitors

### Angiotensin Receptor Neprilysin Inhibitors (ARNI)

**Prototype Drug:** Sacubitril/Valsartan

The Angiotensin Receptor Neprilysin Inhibitor (ARNI) class represents a major advancement in the management of Heart Failure with Reduced Ejection Fraction (HFrEF). The only currently approved drug in this class is a co-crystallized, fixed-dose combination of [[Sacubitril]] and Valsartan.

#### Mechanism of Action

The ARNI drug class provides a dual mechanism of action, combining the inhibition of the [[Renin-Angiotensin-Aldosterone System]] (RAAS) with the enhancement of beneficial neurohumoral pathways:

1. **Neprilysin Inhibition (via Sacubitril):**
   - Sacubitril is a prodrug that undergoes de-esterification to its active metabolite (sacubitrilat).
   - The active metabolite inhibits neprilysin (also known as neutral endopeptidase or NEP), the enzyme responsible for the degradation of several vasoactive peptides.
   - Inhibition leads to increased circulating levels of [[Atrial Natriuretic Peptide]] (ANP), Brain-Type Natriuretic Peptide (BNP), C-type Natriuretic Peptide (CNP), [[bradykinin]], and substance P.
2. **Angiotensin II Receptor Blockade (via Valsartan):**
   - Valsartan selectively blocks the AT1 receptor, preventing the deleterious effects of [[Angiotensin|Angiotensin II]] (AngII).

> [!warning] Diagram Alert
> Flowchart illustrating the dual pathway of ARNI. On one side, Sacubitril blocking Neprilysin leading to increased ANP/BNP and subsequent vasodilation/natriuresis. On the other side, Valsartan blocking AT1 receptors leading to decreased vasoconstriction and aldosterone release.

#### Pharmacological Effects

The combination of these two agents produces a synergistic effect that reverses the maladaptive compensatory mechanisms in the failing heart.

| Target Pathway                | Physiological Effects                                          | Cardiac Benefits                                                                                                                                  |
| :---------------------------- | :------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Neprilysin Inhibition** | $\uparrow$ Natriuretic peptides, $\uparrow$ Bradykinin | Promotes natriuresis, diuresis, and vasodilation. Inhibits [[thrombosis]], [[fibrosis]], and cardiac myocyte hypertrophy. |
| **AT1 Receptor Blockade** | $\downarrow$ Angiotensin II binding                        | Decreases vasoconstriction (reduces afterload), prevents sodium retention and water retention (reduces preload).          |

#### Clinical Indications

- **Chronic Heart Failure**: Sacubitril/Valsartan is a first-line, guideline-directed medical therapy for symptomatic patients with HFrEF (New York Heart Association (NYHA) Class II–III).
- **Therapeutic Strategy**: It is specifically recommended as a replacement for an [[ACE Inhibitors|ACE inhibitor]] or an [[Angiotensin Receptor Blockers|Angiotensin Receptor Blocker]] (ARB) in patients who remain symptomatic despite optimal doses of standard therapy (ACEI/ARB + beta-blocker + mineralocorticoid receptor antagonist). It reduces heart failure hospitalizations and improves overall survival.

#### Adverse Effects

The side effect profile is largely an extension of its pharmacological actions:

- **Hypotension**: Due to profound synergistic vasodilation.
- **[[Hyperkalemia]]**: Secondary to reduced [[aldosterone]] secretion.
- **[[Angioedema]]**: Risk exists due to the accumulation of bradykinin and substance P (both degraded by neprilysin), though the risk is lower than with older investigational drugs.
- **Renal Impairment**: Can alter intra-glomerular hemodynamics leading to a rise in serum [[Routine urine analysis|creatinine]].

#### Contraindications & Drug Interactions

- **ACE Inhibitors**: **Absolute Contraindication.** Combining an ARNI with an ACE inhibitor dramatically increases the risk of life-threatening angioedema. A strict washout period is required when switching a patient from an ACEI to an ARNI.
- **Bilateral Renal Artery Stenosis**: Contraindicated due to the risk of precipitating [[acute renal failure]].

#### High-Yield Clinical Note: The Omapatrilat Comparison

Omapatrilat was an earlier experimental drug known as a vasopeptidase inhibitor that combined both a neprilysin inhibitor and an ACE inhibitor in a single molecule. While highly effective for blood pressure, it was completely abandoned because the simultaneous inhibition of both major pathways for bradykinin degradation (ACE and Neprilysin) caused an unacceptably high rate of severe, life-threatening angioedema. By combining a neprilysin inhibitor with an ARB (Valsartan) instead of an ACEI, Sacubitril/Valsartan achieves similar beneficial effects while preserving a functional degradation pathway for bradykinin, thus making it much safer.

#### Mnemonic for ARNI Actions

**"ARNI saves the failing heart in a VAN"**

- **V** - Vasodilation (decreases afterload)
- **A** - Aldosterone suppression (decreases fibrosis & remodeling)
- **N** - Natriuresis (decreases preload and volume overload)

---


---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
