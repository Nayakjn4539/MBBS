---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Cough
up: 208
---

# Antihistamines in Cough

Antihistamines, specifically **first-generation H1 receptor antagonists**, are frequently used in the management of cough, particularly when it is associated with allergic conditions or upper respiratory tract symptoms.

#### Mechanism of Action in Cough Suppression
*   **[[Anticholinergic drying activity]]**: First-generation antihistamines possess significant anticholinergic properties. They reduce respiratory secretions and decrease postnasal drip, which is a common trigger that stimulates the cough reflex.
*   **Central Sedative Effect**: The ability of these lipophilic drugs to cross the Blood-Brain Barrier leads to a [[sedative property]], which provides additional value in suppressing nocturnal cough and ensuring sleep.
*   **Receptor Blockade**: They competitively block histamine H1 receptors in the respiratory tract, preventing histamine-mediated bronchoconstriction and inflammation associated with an [[allergic cough]].

> [!warning] Diagram Alert
> Flowchart demonstrating the pathophysiology of postnasal drip stimulating the cough center and the site of action of first-generation antihistamines blocking this reflex

#### Commonly Used Antihistamines for Cough
Most commonly, these drugs are formulated as components of combination cough syrups rather than being used as standalone antitussives.
*   **[[Diphenhydramine]]**
*   **Chlorpheniramine**
*   **[[Promethazine]]**

**Mnemonic to remember common antihistamines for cough:**
**C**ough **D**epressing **P**ills
*   **C** = **C**hlorpheniramine
*   **D** = **D**iphenhydramine
*   **P** = **P**romethazine

#### Clinical Indications
*   **Allergic cough**: Highly effective when cough is a manifestation of an allergic reaction.
*   **Cough secondary to postnasal drip**: Useful in upper respiratory tract infections or allergic rhinitis where postnasal drip irritates the pharynx and induces coughing.
*   Often combined with decongestants (e.g., [[pseudoephedrine]], [[Vasopressor Agents#Phenylephrine|phenylephrine]]) to synergistically relieve postnasal drip and nasal congestion.

#### Contraindications and Precautions
*   **[[Productive cough]]**: Antihistamines should be avoided in patients with a productive cough. Their drying anticholinergic effects can thicken the respiratory secretions and sputum, making it harder for the patient to expectorate and clear the airways.
*   **[[Bronchial asthma]]**: They are generally avoided in treating cough associated with bronchial asthma because the thickened mucous plugs can further obstruct the already narrowed airways.

#### Common Adverse Effects
| Adverse Effect | Cause/Mechanism |
| :--- | :--- |
| **[[Sedation]] / Drowsiness** | Due to crossing the blood-brain barrier and central H1 blockade. |
| **Dry mouth** | Due to [[antimuscarinic/anticholinergic properties]]. |
| **Thickened sputum** | Drying effect on respiratory mucosal secretions. |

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
