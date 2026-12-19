---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Glaucoma
up: 110
---

# Beta Adrenergic Blockers for Open Angle Glaucoma

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of beta blockers in the eye reducing aqueous humor production and lowering intraocular pressure

#### Overview
Beta adrenergic blockers are a cornerstone in the topical medical management of open-angle glaucoma and ocular hypertension. They are typically formulated as eye drops or gels and are most often administered every 12 hours. 

#### Mechanism of Action
*   **Primary Action:** Beta blockers lower intraocular pressure (IOP) primarily by decreasing the secretion and production of aqueous humour from the ciliary body of the eye.

#### Classification of Ocular Beta Blockers
These drugs are categorized based on their affinity for specific [[adrenergic receptors]]:

**1. Non-Selective Beta Blockers (Block $\beta_1$ and $\beta_2$ receptors)**
*   **Timolol:** The prototype and most commonly prescribed drug in this class. It is available as a solution or gel (0.25% or 0.5% concentrations).
*   **Levobunolol:** Available as a 0.5% ophthalmic solution.
*   **Carteolol:** Available as a 1% ophthalmic solution.

**2. Selective Beta-1 Blockers (Cardioselective)**
*   **Betaxolol:** A highly selective $\beta_1$ receptor antagonist. It is available as a 0.25% suspension or a 0.5% solution.

#### Pharmacological Profile

| Drug | Selectivity | Typical Formulations | Clinical Notes |
| :--- | :--- | :--- | :--- |
| **Timolol** | Non-selective ($\beta_1$, $\beta_2$) | 0.25%, 0.5% solution/gel | Most common; carries a high risk of respiratory side effects. |
| **Levobunolol** | Non-selective ($\beta_1$, $\beta_2$) | 0.5% solution | Pharmacologically similar to Timolol. |
| **Carteolol** | Non-selective ($\beta_1$, $\beta_2$) | 1% solution | Pharmacologically similar to Timolol. |
| **Betaxolol** | $\beta_1$-selective | 0.25% suspension, 0.5% solution | Reduced incidence of respiratory issues; safest option for asthmatics. |

**Mnemonic to remember ocular beta-blockers:** 
*Use* **C**lear **B**lindness **T**hrough **L**owering
*   **C**arteolol
*   **B**etaxolol
*   **T**imolol
*   **L**evobunolol

#### Adverse Effects
Although administered topically to the eye, these agents can be absorbed into the systemic circulation, leading to classical systemic $\beta$-blocker toxicity:
*   **Respiratory:** Exacerbation of respiratory problems, including precipitation of severe bronchospasm, [[bronchial asthma]] attacks, and worsening of chronic obstructive pulmonary disease (COPD). 
*   **Cardiovascular:** [[Bradycardia]].
*   **Central Nervous System:** Depression.
*   **Genitourinary:** Impotence.

#### Contraindications and Clinical Precautions
*   **[[Asthma]] and [[Chronic Bronchitis|COPD]]:** Non-selective beta blockers (like Timolol) are strictly contraindicated in patients with reactive airway diseases because their use can precipitate severe and potentially life-threatening asthmatic attacks. 
*   If a beta-blocker is absolutely necessary for a patient with asthma or respiratory issues, **betaxolol** is the drug of choice due to its cardioselectivity ($\beta_1$), resulting in a markedly reduced incidence of respiratory complications.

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
