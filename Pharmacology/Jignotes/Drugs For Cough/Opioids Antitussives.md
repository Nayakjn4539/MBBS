---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Cough
up: 206
---

# Opioids Antitussives

### Opioid Antitussives

**Overview**
Opioid antitussives are centrally acting cough suppressants primarily prescribed for the symptomatic relief of a dry cough or non-productive cough. While they belong to the opioid class, they suppress the cough reflex at doses significantly lower than those required for [[analgesia]]. 

**Mechanism of Action**
* **Central Action:** They easily cross the Blood-Brain Barrier and depress the cough center located in the medulla oblongata.
* **Receptor Binding:** These drugs act primarily as agonists at mu opioid receptors within the [[central nervous system]].
* **Peripheral Action:** They may decrease the sensitivity of peripheral cough receptors to irritating stimuli and reduce mucosal secretion.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of centrally acting opioid antitussives on the medullary cough center

### Specific Opioid Antitussive Agents

#### 1. [[Codeine]]
* The standard opioid antitussive against which all other agents are compared.
* **Efficacy:** Highly effective at sub-analgesic doses. 
* **Limitations:** Possesses an addiction liability (though much lower than [[morphine]]).
* **Adverse Effects:** Characterized by notable [[constipation]], drowsiness, nausea, dysphoria, and fatigue.
* **Contraindications:** Should be avoided in patients with [[bronchial asthma]] or [[emphysema]] as it decreases respiratory drive and can precipitate bronchospasm via histamine release.

#### 2. Dextromethorphan
* A synthetic derivative of morphine with antitussive efficacy equal to codeine.
* **Mechanism:** Acts as a centrally active NMDA receptor antagonist and non-selective serotonin reuptake inhibitor; it also antagonizes [[opioid receptors]].
* **Advantages:** It does not cause constipation or mucociliary depression. It lacks analgesic effects and has a very low addiction profile at therapeutic doses.
* **Toxicity:** At extremely high (recreational) doses, it acts as a dissociative anesthetic, causing hallucinations, dysphoria, and severe motor impairment.

#### 3. Pholcodine
* A synthetic opioid derivative that is widely used in certain regions.
* **Advantages:** It has a longer duration of action than codeine, allowing for once- or twice-daily dosing schedules.
* **Profile:** It possesses practically no analgesic properties, no addiction liability, and notably does not cause constipation. Mild drowsiness and nausea can occasionally occur.

#### 4. Noscapine
* A naturally occurring opium alkaloid.
* **Profile:** A potent antitussive without prominent CNS depressant effects at therapeutic doses. It completely lacks addiction liability and analgesic properties.
* **Adverse Effects:** Mild and infrequent, mainly presenting as occasional nausea. High doses may cause bronchoconstriction due to histamine release.

#### 5. Morphine and [[Methadone]]
* Highly potent mu receptor agonists.
* **Usage:** Strictly reserved for severe, intractable cough associated with terminal illnesses like bronchial carcinoma (lung cancer). In these specific palliative cases, the benefits of symptom relief outweigh the high risks of respiratory depression and addiction.

### Comparison of Common Opioid Antitussives

| Drug | Efficacy | Constipation Risk | Addiction Liability | Analgesic Activity | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Codeine** | High | High | Moderate | Yes (Mild) | Standard reference drug; avoid in asthma |
| **Dextromethorphan** | High | None | Low (except at high doses) | None | NMDA receptor antagonist; widely used over-the-counter |
| **Pholcodine** | High | None | None | None | Long-acting alternative |
| **Noscapine** | High | None | None | None | Natural alkaloid; minimal CNS effects |
| **Morphine** | Very High | Very High | High | Yes (High) | Reserved for terminal lung cancer |

### Clinical Guidelines and Contraindications

* **Productive Cough:** Absolute contraindication. Suppressing a productive cough leads to the retention of infected sputum, thickening of airway secretions, and can severely worsen respiratory infections.
* **Pediatrics:** Generally avoided or strictly contraindicated in children under 1 year of age due to their extreme sensitivity to respiratory depression.
* **Respiratory Insufficiency:** Used with extreme caution in patients with chronic obstructive pulmonary disease (COPD) or bronchial asthma.

### Mnemonic to Remember Opioid Antitussive Agents
**"Cough Drops Prevent Nasty Mucus"**
* **C** = Codeine
* **D** = Dextromethorphan
* **P** = Pholcodine
* **N** = Noscapine
* **M** = Morphine / Methadone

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
