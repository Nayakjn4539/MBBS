---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Cough
up: 203
---

# Pharyngeal Demulcents

**Overview**
Pharyngeal demulcents are a class of soothing agents primarily used for the symptomatic relief of a dry cough that originates from throat irritation. Because they do not suppress the central cough center, they are extremely safe and largely devoid of systemic side effects.

**Mechanism of Action**
*   **Physical Protection:** They act locally by forming a viscous, soothing, and protective coating over the inflamed or irritated pharyngeal mucosa.
*   **Receptor Shielding:** This protective layer shields the exposed sensory nerve endings (mechanoreceptors and chemoreceptors) in the throat from mechanical irritation or airflow.
*   **Reduced Signaling:** By coating the mucosa, they successfully **reduce the afferent impulses** transmitted from the throat to the central cough center in the medulla, thereby decreasing the peripheral cough reflex.

> [!warning] Diagram Alert
> flowchart showing pharyngeal demulcent coating the irritated mucosa leading to decreased afferent impulses and peripheral suppression of the cough reflex

**Therapeutic Indications**
*   Symptomatic relief of **dry, tickling, and annoying non-productive cough**.
*   Relief of throat irritation associated with acute pharyngitis or upper respiratory tract infections. 

**Common Formulations**
Pharyngeal demulcents are formulated specifically to maximize contact time with the throat mucosa. They should be allowed to dissolve slowly in the mouth or swallowed slowly.

| Formulation Type | Characteristics | Common Ingredients |
| :--- | :--- | :--- |
| **Lozenges** | Solid, medicated tablets meant to be dissolved slowly in the mouth to constantly lubricate the throat. | Honey, liquorice, pectin, menthol |
| **Cough drops** | Small, hard candies providing a slow release of soothing and mild anesthetic agents. | Eucalyptus, menthol, camphor |
| **Linctuses** | Viscous, syrupy liquid preparations that coat the throat. They must be swallowed slowly without water to prevent washing away the coating. | Simple syrup, glycerine, tolu balsam |

*Note: Many commercially available cough syrups use a demulcent base (like simple syrup) combined with active central cough suppressants (like codeine or dextromethorphan) or [[expectorants]].*

**Mnemonic**
To easily remember the common forms of Pharyngeal Demulcents, remember they act **"Like a Cooling Layer" (LCL)** over the throat:
*   **L** - **Lozenges**
*   **C** - **Cough drops**
*   **L** - **Linctuses**

**Clinical Pearls & Prescribing Precautions**
*   **Symptomatic Only:** These agents do not alter the underlying pathology or clear respiratory secretions; they strictly offer temporary symptomatic comfort.
*   **Diabetic Precautions:** Traditional lozenges and linctuses have a very high sugar content. Consequently, **sugar-free preparations** should always be prescribed for patients with [[diabetes mellitus]] to avoid triggering hyperglycemia.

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
