---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Cardiac Glycosides
up: 587
Date: 2026-11-03
Time: 11:25
video link:
---
# Nesiritide

#### Overview
* **Class:** B-type natriuretic peptide (BNP) analogue / Vasodilator.
* **Nature:** It is a recombinant form of human brain natriuretic peptide (BNP).
* **Role in Therapy:** Primarily utilized in the acute management of cardiovascular conditions, specifically targeting [[heart failure]].

#### Mechanism of Action
* Nesiritide acts as an agonist at the natriuretic peptide receptors located on vascular smooth muscle and [[Mechanisms maintining Fluidity of Blood|endothelial cells]].
* Binding to these receptors activates membrane-bound guanylyl cyclase.
* This activation leads to a significant increase in intracellular levels of cyclic guanosine monophosphate (cGMP).
* Elevated cGMP promotes smooth muscle relaxation, leading to generalized vasodilation.
* In the kidneys, it promotes natriuresis (excretion of [[sodium]]) and diuresis (excretion of water), effectively opposing the [[renin-angiotensin-aldosterone system]] (RAAS).

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of Nesiritide from receptor binding on vascular smooth muscle to cGMP production, resulting in vasodilation, diuresis, and natriuresis.

#### Hemodynamic and Renal Effects
| System/Organ | Pharmacological Effect | Clinical Outcome |
| :--- | :--- | :--- |
| **[[Blood Vessels]]** | Venous and arterial vasodilation | Decreases both preload and afterload; effectively lowers [[blood pressure]]. |
| **[[Heart]]** | Reduces ventricular filling pressure | Relieves symptoms of pulmonary congestion and improves [[cardiac output]]. |
| **[[Kidney]]** | Increases glomerular filtration rate ([[Measurement of GFR\|GFR]]) and decreases sodium reabsorption | Promotes diuresis and natriuresis; reduces overall [[Blood Volume Measurement\|blood volume]]. |

#### Clinical Indications
* **Acute decompensated heart failure (ADHF):** Used for the short-term treatment of patients with acutely decompensated congestive heart failure who experience [[Common Respiratory symptoms#Dyspnea|dyspnea]] at rest or with minimal physical activity.
* *Note on Route of Administration:* Administered via the parenteral route (pharmacological texts note it can be given via the subcutaneous route or as an intravenous infusion).

#### Adverse Effects & Contraindications
* **Hypotension:** The most common and dose-limiting adverse effect due to its profound vasodilatory properties. Requires close blood pressure monitoring.
* **Renal dysfunction:** May cause an elevation in serum creatinine levels, necessitating close monitoring of [[Renal Function Tests|renal function]].
* **Headache:** Secondary to cerebral vasodilation.
* **Nausea** and **dizziness**.
* **Contraindications:** Avoid in patients with [[cardiogenic shock]] or systolic blood pressure < 90 mm Hg. 

#### Clinical Context: Comparison with Newer Agents
* Current pharmacological principles favor the *inhibition of degradation* of endogenous natriuretic peptides over the direct administration of synthetic agonists like Nesiritide.
* Drugs like [[Sacubitril]]/Valsartan (an angiotensin receptor-neprilysin inhibitor or ARNI) block neprilysin, the enzyme responsible for degrading endogenous [[atrial natriuretic peptide]] (ANP), BNP, and C-type natriuretic peptide (CNP). 
* This neprilysin inhibition enhances the body's intrinsic regulation of plasma levels and tissue levels of these peptides, which has proven to be a superior long-term therapeutic strategy for heart failure compared to giving direct agonists.

#### Mnemonic for Nesiritide Effects
Remember the acronym **BNP**:
* **B** - **B**lood pressure drops (due to potent vasodilation)
* **N** - **N**atriuresis (loss of sodium)
* **P** - **P**eeing (promotes diuresis to reduce blood volume)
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

