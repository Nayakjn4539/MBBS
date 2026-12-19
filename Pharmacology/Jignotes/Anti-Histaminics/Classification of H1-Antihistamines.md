---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Histaminics
up: 122
---

# Classification of H1-Antihistamines

### Classification Based on Generation and BBB Penetration

The H1-Antihistamines are primarily divided into two major generations based on their ability to cross the Blood-Brain Barrier and their specificity for the receptor.

#### 1. First-Generation H1-Antihistamines
These are the older, classic H1-receptor blockers that are widely used because they are highly effective and inexpensive. 
*   **Key Characteristics:** They readily penetrate the [[Central Nervous System]] and cause marked [[Sedation]]. They also tend to lack high receptor specificity, interacting with other receptors (such as cholinergic, alpha-adrenergic, and serotonergic receptors), which produces a variety of unwanted adverse effects. 

#### 2. Second-Generation H1-Antihistamines
These are newer agents specifically designed to minimize central effects.
*   **Key Characteristics:** They are highly specific for peripheral H1 Receptors. These molecules are structurally made polar, often by adding carboxyl groups (e.g., Cetirizine is the carboxylated derivative of Hydroxyzine). Because of this polarity, they do not cross the Blood-Brain Barrier effectively and cause significantly less CNS depression than first-generation drugs.

> [!warning] Diagram Alert
> flowchart showing the division of H1-antihistamines into first and second generations with their defining characteristics and blood-brain barrier penetration differences

---

### Chemical Classification of First-Generation Agents

The first-generation H1-Antihistamines are sub-classified based on their diverse chemical structures. 

*   **Ethanolamines:** These possess significant antimuscarinic activity and have a highly pronounced tendency to induce Sedation. 
    *   *Examples:* [[Diphenhydramine]], [[Dimenhydrinate]], Clemastine, Carbinoxamine.
*   **Alkylamines:** These are among the most potent H1 antagonists and are generally less prone to produce drowsiness compared to other first-generation classes, making them more suitable for daytime use (though Sedation still occurs in a significant proportion of patients).
    *   *Examples:* Chlorpheniramine, Brompheniramine.
*   **Piperazines:** This group is known for long-acting compounds that are widely used for skin allergies and [[motion sickness]].
    *   *Examples:* Hydroxyzine, Cyclizine, Meclizine.
*   **Phenothiazines:** Frequently used for their antiemetic properties along with antihistaminic effects.
    *   *Examples:* [[Promethazine]].
*   **Ethylenediamines:** These are highly specific H1 antagonists but commonly cause gastrointestinal side effects.
    *   *Examples:* Pyrilamine.
*   **Piperidines:** 
    *   *Examples:* Cyproheptadine.
*   **Tricyclic dibenzoxepins:** This class includes potent H1 antagonists that also display significant H2 antagonist activity and anticholinergic effects.
    *   *Examples:* [[Doxepin]].

**Mnemonic to remember First-Generation Chemical Classes:**
**E**very **A**llergic **P**erson **P**refers **E**ffective **P**ill **T**herapy
(*Ethanolamines, Alkylamines, Piperazines, Phenothiazines, Ethylenediamines, Piperidines, Tricyclics*)

---

### Classification Based on Clinical Sedative Potential

From a practical clinical perspective, H1-Antihistamines are often categorized by their propensity to cause drowsiness and CNS depression.

#### 1. Highly Sedative
These drugs strongly depress the Central Nervous System and are often utilized when concurrent Sedation is desired (e.g., severe pruritus disrupting sleep).
*   Diphenhydramine
*   Dimenhydrinate
*   Promethazine
*   Hydroxyzine

#### 2. Moderately Sedative
*   Pheniramine
*   Cyproheptadine
*   Meclizine

#### 3. Mildly Sedative
These are potent agents but have a slightly lower central depressant profile among the older drugs.
*   Chlorpheniramine
*   Dexchlorpheniramine
*   Dimethindene
*   Clemastine

#### 4. Second Generation (Non-sedating / Low Sedation)
These agents lack significant central depressant properties at therapeutic doses.
*   **Least Sedating:** Desloratadine, Fexofenadine, Loratadine.
*   **Partially / Mildly Sedating (at higher doses):** Cetirizine, Levocetirizine.
*   **Other Agents:** Azelastine, Mizolastine, Ebastine, Rupatadine.

*Note on Active Metabolites:* Several second-generation drugs are active metabolites of older drugs. For example, Cetirizine is a metabolite of Hydroxyzine, Fexofenadine is a metabolite of Terfenadine, and Desloratadine is a metabolite of Loratadine.

**Mnemonic for highly tested Second-Generation Antihistamines:**
**F**exofenadine **L**eaves **C**hests **D**efinitely **C**lear
(*Fexofenadine, Loratadine, Cetirizine, Desloratadine, Levocetirizine*)

---

### Comparison of First and Second Generation H1-Antihistamines

| Feature | First-Generation H1-Antihistamines | Second-Generation H1-Antihistamines |
| :--- | :--- | :--- |
| **Blood-Brain Barrier Penetration** | Readily penetrates (highly lipid-soluble) | Poor penetration (polar/carboxylated molecules) |
| **Receptor Specificity** | Low (blocks cholinergic, alpha-adrenergic, serotonergic receptors) | High (specific for peripheral H1 Receptors) |
| **Sedation** | High to Mild | Minimal to None |
| **Anticholinergic Effects** | High (e.g., dry mouth, urinary retention) | Minimal |
| **Clinical Uses** | Allergy, motion sickness, insomnia, antiemetic | Allergic rhinitis, chronic urticaria |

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
