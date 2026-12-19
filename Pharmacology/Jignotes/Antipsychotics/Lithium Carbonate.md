---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 476
---
# Lithium Carbonate

**Lithium Carbonate** is a small monovalent cation used primarily as a mood stabilizer in psychiatry. It mimics the role of the sodium ion in excitable tissues and permeates voltage-gated sodium channels to alter [[action potential]] generation.

#### Mechanism of Action

The exact mechanism of [[Lithium]] is complex and multi-targeted, affecting multiple intracellular signaling pathways:

- **Inhibition of Inositol Monophosphatase**: Lithium inhibits the breakdown of inositol phosphates (IP), leading to a depletion of cellular inositol and dampening of the PLC-IP3-Ca2+ pathway.
- **Inhibition of Protein Kinases**: It decreases the activity of protein kinase C (PKC) and glycogen synthase kinase-3 beta (GSK-3Î²).
- **Ion substitution**: It is capable of replacing [[sodium]] to support a single action potential, but since it is not effectively pumped out by the Na+/K+-ATPase, it accumulates intracellularly, leading to partial loss of intracellular [[potassium]] and subsequent cellular depolarization.

> [!warning] Diagram Alert
> Flowchart illustrating the intracellular pathways inhibited by Lithium, specifically focusing on the blockade of inositol monophosphatase and GSK-3 beta

#### Pharmacokinetics

- **Absorption**: Rapidly and almost completely absorbed after oral administration.
- **Distribution**: Widely distributed in [[total body water]]; it does not bind to [[plasma proteins]]. Peak plasma concentrations occur 2 to 4 hours post-dose, but peak [[central nervous system]] levels are delayed by about 3 hours.
- **Metabolism**: It is not metabolized in the body.
- **Elimination**: Renally eliminated; roughly 80% is reabsorbed in the proximal renal tubule. Its half-life ($t_{1/2}$) is approximately 24 hours, although it can be longer in the elderly or those with renal insufficiency.
- **Dosing**: Often dosed once daily at night to minimize renal adverse effects and allow for morning trough measurements.

#### Indications

- **[[Bipolar Disorder]]**: Prophylaxis and maintenance to prevent manic and depressive episodes.
- **Acute Mania**: Highly effective, though onset of action can be slow (5-7 days).
- **Unipolar Depression**: Used as an adjunct treatment when patients do not fully respond to standard antidepressants (SSRIs/SNRIs).

#### Therapeutic Drug Monitoring (TDM)

Lithium possesses a very narrow therapeutic index, necessitating frequent therapeutic drug monitoring.

- **Timing of sample**: Blood samples must be drawn 12 hours after the last dose, typically after 5-7 days of continuous dosing to ensure steady state.

| Clinical Scenario                                       | Target Serum Concentration                                                        |
| :------------------------------------------------------ | :-------------------------------------------------------------------------------- |
| **[[Mycobacterium Tuberculosis#Prophylaxis\|Prophylaxis]]**                                     | 0.6 - 1.0 mEq/L                                                              |
| **Acute Mania**                                     | 1.0 - 1.5 mEq/L (or 0.8-1.2 mEq/L depending on specific guidelines) |
| **[[Folate#Toxicity\|Toxicity]] Threshold**                              | > 1.5 mEq/L                                                              |
| **Severe Toxicity/Indication for Hemodialysis** | > 4.0 mEq/L to 5.2 mEq/L or in cases of severe renal dysfunction     |

#### Adverse Effects and Toxicity

The side effects of Lithium are widespread. Some subside over time, while others require intervention or drug discontinuation.

**Mnemonic to remember Lithium Side Effects:** **HOTHEAD**

- **H** - *[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]]**: Causes a benign, diffuse [[goiter]] or overt hypothyroidism. Requires routine [[Thyroid-Stimulating Hormone|TSH]] monitoring.
- **O** - **[[Obesity]]**: Weight gain is a common reason for non-compliance.
- **T** - **Tremor**: A fine tremor is a normal side effect. A _coarse tremor_ is an early sign of lithium toxicity.
- **H** - **[[Hypercalcemia]]**: Resulting from lithium-induced [[hyperparathyroidism]].
- **E** - **Ebstein's anomaly**: A teratogenic effect involving a congenital cardiac defect of the tricuspid valve. Contraindicated in the 1st trimester of pregnancy.
- **A** - **Acne**: Dermatological eruptions are common.
- **D** - **[[Diabetes Insipidus]]** (Nephrogenic): Lithium has a high affinity for the epithelial sodium channel (ENaC), accumulating in distal tubular cells and inhibiting [[Antidiuretic Hormone|vasopressin]] action, resulting in polyuria and polydipsia. _Treatment of choice for this specific side effect is the diuretic Amiloride_.

_Signs of Severe Acute Toxicity:_ Ataxia, dysarthria, slurred speech, severe nausea, profuse diarrhea, circulatory collapse, convulsions, and [[coma]].

#### Drug Interactions

Any factor causing sodium depletion or altering renal perfusion will increase the tubular reabsorption of Lithium, dramatically increasing the risk of toxicity.

| Interacting Drug / Factor               | Effect on Lithium Levels | Mechanism                                                                                                                              |
| :-------------------------------------- | :----------------------- | :------------------------------------------------------------------------------------------------------------------------------------- |
| **[[Thiazide diuretics]]**              | **â†‘â†‘ Increases**         | Causes sodium depletion, prompting a compensatory increase in proximal tubular reabsorption of both Na+ and Li+.          |
| **NSAIDs** (e.g., [[Indomethacin]]) | **â†‘ Increases**          | Decreases renal clearance by altering renal perfusion via prostaglandin inhibition.                                   |
| **ACE inhibitors** / **[[Angiotensin Receptor Blockers\|ARBs]]**   | **â†‘ Increases**          | Reduces glomerular filtration rate and alters sodium/water balance (especially Lisinopril which is 100% renally cleared). |
| **[[Metabolic Acidosis\|Dehydration]]** / **Low salt diet** | **â†‘ Increases**          | Leads to intense proximal sodium (and lithium) retention.                                                                      |

#### Management of Lithium Toxicity

1.  **Discontinuation**: Immediately stop the offending drug.
2.  **Supportive Care**: Intubation if necessary, fluid and electrolyte balance correction, and continuous cardiac monitoring.
3.  **Elimination**: Hemodialysis is the most effective means of removing the drug from the body and is indicated for severe toxicity (levels > 4.0 - 5.2 mEq/L), severe renal impairment, or severe neurological symptoms. There is no specific antidote for lithium.


---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
