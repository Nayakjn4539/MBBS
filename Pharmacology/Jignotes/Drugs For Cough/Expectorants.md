---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Cough
up: 204
---

# Expectorants

### Definition
Expectorants, also known as Mucokinetics, are agents that increase the volume of bronchial secretion or reduce its viscosity, facilitating its removal by the cough reflex. They help in relieving the irritated respiratory tract. Notably, they do not directly alter ciliary beat frequency or mucociliary clearance.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanisms of action of different expectorant classes (reflex vs. direct secretory action) leading to sputum expulsion

### Indications
*   **Productive cough**: They are indicated for clearing airway mucus in productive coughs. Suppression of a productive cough using antitussives is harmful, as it may lead to retained secretions and subsequent respiratory infections; hence, expectorants and [[mucolytics]] are used to aid clearance.

### Classification and Mechanism of Action
Expectorants are broadly classified based on their physiological action and source:

#### 1. Direct Secretion Enhancers & Salts
*   **[[Sodium citrate]]** and **Potassium citrate**: These increase bronchial secretion through a direct salt action.
*   **Potassium iodide**: It is directly secreted by the bronchial glands and irritates the airway mucosa to stimulate fluid production.
*   **Ammonium chloride** and **Ipecacuanha**: These are nauseating agents that reflexly increase respiratory secretions via gastric irritation.

#### 2. Plant Products
*   **Guaiphenesin** (also known as **glyceryl guaiacolate**), **Vasaka**, **Terpin hydrate**, and **Tolu balsam**: These are natural products supposed to enhance bronchial secretion and mucociliary function while being secreted by the tracheobronchial glands.

### Specific Agents and Side Effects

| Agent | Mechanism & Characteristics | Clinical Notes & Adverse Effects |
|---|---|---|
| **Guaiphenesin** | Plant product; enhances mucociliary function. | The only expectorant currently approved by the US-FDA. Widely used for symptomatic relief of cough. |
| **Potassium iodide** | Secreted by bronchial glands, irritates airway mucosa. | Prolonged use can affect thyroid function and produce iodism. Generally obsolete in modern practice. |
| **Ammonium chloride** | Acts via reflex mechanisms from the stomach. | Nauseating properties limit its overall tolerability. |
| **Sodium citrate** / **Potassium citrate** | Acts via direct salt action. | Often combined in various over-the-counter cough syrups. |
| **Vasaka** & **Tolu balsam** | Plant-derived secretagogues. | Often found in traditional and herbal cough formulations. |

### Clinical Efficacy and Guidelines
*   There is no conclusive objective evidence proving that most currently available expectorants are highly effective.
*   Consequently, the US-FDA has stopped the marketing of all expectorants with the exception of Guaiphenesin.
*   Non-pharmacological measures, such as **steam inhalation** and **proper hydration**, are frequently emphasized as they are often more helpful in clearing airway mucus than pharmacological agents.

**Mnemonic for Common Expectorants:**
To remember the major expectorant drugs, use the phrase "**PAST VG**":
*   **P**otassium iodide
*   **A**mmonium chloride
*   **S**odium citrate
*   **T**olu balsam
*   **V**asaka
*   **G**uaiphenesin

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
