---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 756
---

# Cimetidine

Cimetidine is the prototype drug of the histamine H2 receptor antagonist class, primarily utilized for the reduction of gastric acid secretion in various acid-peptic disorders.

#### Mechanism of Action
*   **Target Binding:** Cimetidine acts as a reversible competitive antagonist of [[histamine]] at the H2 receptors located on the basolateral membrane of [[parietal cells]].
*   **Acid Suppression:** By blocking these receptors, it dose-dependently suppresses basal, nocturnal, and stimulated gastric acid secretion.
*   **Secondary Effects:** It attenuates the secretory response to other secretagogues (like [[acetylcholine]] and [[gastrin]]) because it removes the permissive amplifying role of histamine.
*   It also reduces the volume of gastric juice, pepsin content, and intrinsic factor secretion, though normal vitamin B12 absorption is generally not interfered with.

> [!warning] Diagram Alert
> Flowchart demonstrating the basolateral membrane of a parietal cell, showing the H2 receptor being competitively blocked by cimetidine, leading to decreased intracellular cAMP and subsequent reduction in H+ ion secretion via the proton pump.

#### Pharmacokinetics
*   **Absorption & Bioavailability:** It is adequately absorbed orally but undergoes first-pass hepatic metabolism, resulting in an oral bioavailability of 60-80%.
*   **Distribution:** It is highly hydrophilic, leading to poor penetration across the Blood-Brain Barrier under normal circumstances. However, it crosses the placental barrier and is excreted into [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]].
*   **Metabolism & Excretion:** Approximately two-thirds of the dose is excreted unchanged in the urine and [[bile]], with the remainder excreted as oxidized metabolites. 
*   **Half-life:** The elimination half-life is approximately 2 to 3 hours, but the duration of action is longer and dose-dependent.
*   *Note:* Dose reduction is required in patients with [[Acute renal failure|renal failure]].

#### Clinical Uses
| Indication | Description & Details |
| :--- | :--- |
| **[[Peptic Ulcer Disease]]** | Used for the healing of both gastric ulcers and [[duodenal ulcers]]. |
| **[[Gastro-oesophageal reflux Disease\|Gastroesophageal Reflux Disease]] (GERD)** | Indicated for mild or uncomplicated stage-1 cases of GERD to relieve symptoms. |
| **Stress Ulcers** | Intravenous infusion is highly effective in preventing gastric erosions and gastrointestinal hemorrhage in acutely stressful situations (e.g., hepatic coma, severe trauma, prolonged surgery). |
| **[[Zollinger-Ellison Syndrome]]** | High doses (e.g., 300 mg 3-4 times a day) are used to manage this gastric hypersecretory state caused by a gastrinoma. |
| **[[Aspiration Pneumonia]] Prophylaxis** | Administered preoperatively to reduce the acidity and volume of gastric contents, minimizing the risk of aspiration during anesthesia. |
| **[[Urticaria]]** | Used as an adjuvant treatment alongside H1 receptor antagonists for cases of urticaria that do not respond to H1 blockers alone. |

#### Adverse Effects
Cimetidine is generally well-tolerated, but it has a higher incidence of side effects compared to newer H2-blockers (like [[ranitidine]] or [[famotidine]]).
*   **Common/Minor Effects:** [[Acute Diarrhoeal Diseases|Diarrhea]], headache, drowsiness, fatigue, muscular pain, and [[constipation]].
*   **Central Nervous System Effects:** Because it can cross the BBB at high doses or in susceptible individuals, it can cause confusion, delirium, hallucinations, and slurred speech, predominantly seen following intravenous administration or in elderly patients.
*   **Endocrine Effects:** It possesses antiandrogenic properties and increases prolactin levels. This can lead to dose- and time-dependent [[gynecomastia]] and impotence in males, and galactorrhea in females. These effects resolve upon discontinuation of the drug.
*   **Hematological Effects:** Chronic administration has been rarely associated with [[Drug Induced Thrombocytopenia|thrombocytopenia]] and [[vitamin B12 deficiency]].

#### Drug Interactions
Cimetidine is notorious for its significant pharmacokinetic interactions, primarily because it is a potent inhibitor of hepatic cytochrome P450 enzymes.
*   **Metabolism Inhibition:** It strongly inhibits the metabolism of many concurrent medications, leading to increased plasma concentrations and potential toxicity of drugs such as [[Warfarin Sodium|warfarin]], [[phenytoin]], theophylline, chlordiazepoxide, and [[barbiturates]].
*   **Renal Secretion:** It competes for and inhibits the renal tubular secretion of certain basic drugs.

> **Mnemonic for Cimetidine Side Effects & Interactions: "CIMET"**
> *   **C**NS effects (Confusion/delirium in the elderly)
> *   **I**mpotence
> *   **M**etabolism inhibitor (potent CYP450 inhibitor)
> *   **E**nlarged breasts (Gynecomastia)
> *   **T**hrombocytopenia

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
