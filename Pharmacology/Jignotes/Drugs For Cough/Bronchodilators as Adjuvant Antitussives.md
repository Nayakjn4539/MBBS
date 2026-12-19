---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Cough
up: 209
---

# Bronchodilators as Adjuvant Antitussives

### Mechanism of Action as Adjuvant Antitussives

[[Bronchodilators]] are not primary antitussives but serve a vital adjuvant role in specific clinical scenarios. Their efficacy in relieving cough relies on addressing the underlying airway mechanics rather than directly suppressing the medullary cough center.

*   **Reversal of Bronchospasm:** Bronchospasm itself can induce or severely aggravate a cough. The stimulation of pulmonary receptors often triggers a simultaneous reflex of both cough and bronchoconstriction. This is especially prominent in individuals suffering from bronchial hyperreactivity (e.g., in [[bronchial asthma]]). By relaxing the airway smooth muscle, bronchodilators interrupt this reflex arc.
*   **Enhancement of Secretion Clearance:** By dilating the airways, these drugs significantly increase the surface airflow velocity during the mechanical act of coughing. This increased velocity forcefully shears mucus off the airway walls, improving the effectiveness of the cough in expelling tenacious secretions.

> [!warning] Diagram Alert
> flowchart showing how bronchospasm triggers pulmonary cough receptors and how bronchodilators break this reflex cycle while increasing expiratory airflow velocity

### Clinical Indications

Bronchodilators must be used judiciously in the management of cough. They are **not** indicated for routine or empirical use in every patient presenting with a cough.

*   **Appropriate Use:** They should *only* be prescribed when a clear element of bronchoconstriction or airway hyperreactivity is clinically evident alongside the cough.
*   **Inappropriate Use:** They are ineffective and potentially harmful if used for simple, uncomplicated viral respiratory tract infections or dry, non-spasmodic coughs lacking an underlying obstructive airway component.

### Important Clinical Considerations & Fixed-Dose Combinations (FDCs)

The pharmaceutical market often promotes Fixed-Dose Combinations of cough medications, but combining bronchodilators with other cough agents poses significant pharmacological issues.

| Consideration | Pharmacological Rationale |
| :--- | :--- |
| **Differing Pharmacokinetics** | The time-course of action (onset, peak, and duration) of a bronchodilator rarely matches that of a centrally acting antitussive or expectorant. This mismatch leads to subtherapeutic or toxic levels of one component if dosed based on the other. |
| **Indiscriminate Use** | Bundling these agents together encourages empirical prescribing for all types of coughs, exposing patients without bronchospasm to the unnecessary adverse effects of bronchodilators (e.g., tremors, palpitations). |
| **Regulatory Status** | Due to the lack of therapeutic justification, the combination of a centrally acting antitussive with a bronchodilator (or with an antihistaminic having high atropinic activity) has been banned by regulatory authorities in countries like India, though irrational formulations sometimes still circulate. |

### Commonly Used Agents

When indicated as an adjuvant for cough with bronchospasm, the following Beta-2 adrenergic agonists are frequently utilized (often via metered-dose inhalers, nebulizers, or oral syrups):
1.  **Salbutamol** (Albuterol)
2.  **Terbutaline** 

*Mnemonic to remember the adjuvant role of Bronchodilators in Cough:*
**ARC**
*   **A**irflow velocity is significantly increased during the cough.
*   **R**eceptors (pulmonary) are less stimulated as airway smooth muscle relaxes.
*   **C**learance of respiratory secretions is highly improved.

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
