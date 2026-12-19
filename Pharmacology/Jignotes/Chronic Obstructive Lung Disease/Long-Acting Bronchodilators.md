---
status: pending
tags: []
subject: Pharmacology
topic: Chronic Obstructive Lung Disease
up: 219
---

# Long-Acting Bronchodilators

### Long-Acting Bronchodilators in COPD

Chronic Obstructive Pulmonary Disease ([[Chronic Bronchitis|COPD]]) management relies heavily on bronchodilator therapy to reduce symptoms, decrease the frequency and severity of exacerbations, and improve exercise tolerance and overall health status. The cornerstone of maintenance therapy for COPD involves long-acting bronchodilators, specifically Long-Acting Beta-2 Agonists (LABA) and Long-Acting Muscarinic Antagonists (LAMA). 

> [!warning] Diagram Alert
> Flowchart showing the sympathetic vs. parasympathetic control of bronchial smooth muscle and the precise target sites of LABA (beta-2 receptors) and LAMA (M3 receptors)

#### 1. Long-Acting Beta-2 Agonists (LABA)
LABA medications provide sustained bronchodilation and protect against bronchoconstriction for extended periods. They are formulated for maintenance therapy and are administered on a scheduled basis.

**Mechanism of Action:**
*   Selective stimulation of beta-2 adrenergic receptors on the airway smooth muscle.
*   Activation of adenylyl cyclase leads to an increase in intracellular [[cyclic AMP]] ([[Adenylyl Cyclase-cAMP System|cAMP]]).
*   Increased cAMP activates protein kinase A, which lowers intracellular calcium and leads to smooth muscle relaxation and bronchodilation.

**Drug Classification & Pharmacokinetics:**
*   **Twice-Daily LABAs (12-hour duration):**
    *   **Salmeterol:** Slow onset of action; highly lipophilic, causing it to persist in the cell membrane.
    *   **Formoterol / Arformoterol:** Rapid onset of action but still maintains a long duration (~12 hours).
*   **Once-Daily Ultra-LABAs (>24-hour duration):**
    *   **Indacaterol**, **Vilanterol**, and **Olodaterol**.
    *   *Note:* Once-daily LABAs have been shown to be more effective in COPD patients compared to twice-daily agents or frequent short-acting bronchodilators.

**Adverse Effects:**
*   Skeletal muscle tremors (most common).
*   [[Tachycardia]] and palpitations (due to reflex action or direct beta-1 crossover at higher doses).
*   [[Hypokalemia]] (cAMP drives potassium into cells).

#### 2. Long-Acting Muscarinic Antagonists (LAMA)
Parasympathetic tone is the major reversible factor in COPD, making antimuscarinic drugs highly efficacious in these patients.

**Mechanism of Action:**
*   Act as competitive antagonists at [[muscarinic receptors]] in the respiratory tract.
*   Designed to have greater selectivity towards the M3 receptor on airway smooth muscle.
*   Blockade of M3 receptors prevents [[acetylcholine]]-induced bronchoconstriction and reduces mucus hypersecretion.

**Drug Classification & Pharmacokinetics:**
*   These agents are quaternary ammonium compounds, meaning they are poorly absorbed systemically and do not cross the Blood-Brain Barrier, minimizing systemic and [[central nervous system]] side effects. 
*   **Once-Daily LAMAs:**
    *   **Tiotropium:** Dissociates very slowly from the M3 receptor, providing a sustained 24-hour effect. 
    *   **Umeclidinium**, **Revefenacin**.
*   **Twice-Daily LAMA:**
    *   **Aclidinium**.

**Adverse Effects:**
*   Primarily localized anticholinergic effects due to poor systemic absorption.
*   Dry mouth (most frequent).
*   Scratching sensation in the trachea and cough.
*   *Systemic risks (rare but possible in susceptible individuals):* [[Urinary retention]] (especially in older men with [[benign prostatic hyperplasia]]) and precipitation of closed-angle glaucoma.

#### 3. Clinical Application & Combination Therapy in COPD

Treatment of COPD progresses in a stepwise fashion depending on patient symptoms and exacerbation history.

*   **Monotherapy:** Either a LABA or a LAMA can be used as initial maintenance therapy.
*   **Combination Therapy (LABA + LAMA):** 
    *   Patients whose symptoms are inadequately controlled by monotherapy are stepped up to a combined LABA/LAMA inhaler.
    *   The combination provides synergistic bronchodilation by targeting both the sympathetic (relaxing) and parasympathetic (constricting) pathways simultaneously.
*   **Triple Therapy (LABA + LAMA + ICS):** 
    *   For severe COPD with frequent exacerbations and chronic bronchitis, an Inhaled Corticosteroid (ICS) is added.
    *   If exacerbations continue despite triple therapy, additional agents like **Roflumilast** (an oral phosphodiesterase-4 inhibitor) may be initiated.

#### Mnemonic for Long-Acting Bronchodilators

**LABA Drugs:** "**F**ast **S**econd **W**ind **I**n **O**bstructive" lungs
*   **F**ormoterol
*   **S**almeterol
*   **V**ilanterol (*Wind = V*)
*   **I**ndacaterol
*   **O**lodaterol

**LAMA Drugs:** "**T.A.U.R.**" (Like a bull opening up the airways)
*   **T**iotropium
*   **A**clidinium
*   **U**meclidinium
*   **R**evefenacin

#### Comparison Summary Table

| Feature | LABA (Long-Acting Beta-2 Agonists) | LAMA (Long-Acting Muscarinic Antagonists) |
| :--- | :--- | :--- |
| **Primary Target** | Beta-2 adrenergic receptors | M3 muscarinic receptors |
| **Intracellular Effect** | Increases cAMP | Blocks IP3 / DAG pathway |
| **Autonomic Pathway** | Mimics sympathetic system | Blocks parasympathetic system |
| **Prototype Drugs** | Salmeterol, Formoterol, Indacaterol | Tiotropium, Aclidinium, Umeclidinium |
| **Classic Side Effects** | Tremors, tachycardia, hypokalemia | Dry mouth, urinary retention, [[glaucoma]] |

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
