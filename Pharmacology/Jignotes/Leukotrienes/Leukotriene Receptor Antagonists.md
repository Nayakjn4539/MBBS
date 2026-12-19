---
status: pending
tags: []
subject: Pharmacology
topic: Leukotrienes
up: 153
---

# Leukotriene Receptor Antagonists

### Leukotriene Receptor Antagonists (LTRAs)

Leukotriene Receptor Antagonists are a class of oral medications primarily used in the management of allergic and respiratory conditions. They act by intercepting the inflammatory cascade mediated by endogenously produced leukotrienes. 

#### Classification and Examples
The drugs that modulate the leukotriene pathway are broadly categorized into two groups based on their mechanism:
1. **Leukotriene Receptor Antagonists (LTRAs):** 
   * Montelukast
   * Zafirlukast
   * Pranlukast
2. **[[5-Lipoxygenase Inhibitors]] (Related Modifiers):** 
   * Zileuton

---

### Mechanism of Action

To understand the mechanism of LTRAs, it is essential to understand the physiological role of leukotrienes:
* [[Arachidonic acid]] is converted by the enzyme 5-lipoxygenase (with the help of 5-lipoxygenase-activating protein or FLAP) into leukotrienes.
* The cysteinyl leukotrienes (LTC4, LTD4, and LTE4) are potent inflammatory mediators. They bind to the CysLT1 receptor found on bronchial smooth muscle cells and airway macrophages. 
* Activation of these receptors leads to profound bronchoconstriction, increased vascular permeability (leading to edema), and enhanced mucus secretion.

**Action of LTRAs:**
* Drugs like Montelukast and Zafirlukast act as highly selective, competitive antagonists at the **CysLT1 receptor**.
* By blocking these receptors, they effectively inhibit the actions of LTC4 and LTD4 on the bronchial smooth muscle and vascular endothelium, thereby preventing bronchospasm and reducing airway inflammation.

> [!warning] Diagram Alert
> Flowchart showing the arachidonic acid cascade via the 5-lipoxygenase pathway to form cysteinyl leukotrienes, indicating the exact blockade sites for Zileuton at the enzyme level and Montelukast/Zafirlukast at the CysLT1 receptor level

---

### Pharmacokinetics

* **Absorption:** They are well absorbed orally. Montelukast can be given once daily (usually in the evening), making it highly compliant for pediatric patients. 
* **Metabolism:** Extensive hepatic metabolism. 
  * Montelukast is primarily metabolized by CYP3A4 and CYP2C9. 
  * Zafirlukast acts as an inhibitor of certain cytochrome P450 enzymes (like CYP2C9 and CYP3A4), which can lead to significant drug interactions (e.g., increasing levels of warfarin or phenytoin).
* **Excretion:** Primarily excreted in the feces via biliary elimination.

---

### Clinical Uses (Indications)

* **[[Bronchial Asthma]]:** Used as add-on or adjuvant maintenance therapy in mild-to-moderate persistent asthma. They are typically used alongside or as an alternative to inhaled corticosteroids (ICS), though they are less efficacious than ICS as monotherapy.
* **Aspirin-Exacerbated Respiratory Disease (AERD):** Highly effective in patients with asthma induced by NSAIDs or aspirin, as this condition is driven by a shunt of arachidonic acid metabolism towards excess leukotriene production.
* **[[Allergic Rhinitis]]:** Used for symptomatic relief in seasonal and perennial allergic rhinitis.
* **Exercise-induced bronchospasm:** Used prophylactically to prevent acute bronchoconstriction triggered by physical exertion.

---

### Adverse Effects

LTRAs are generally considered to be very safe and are well-tolerated, but they can occasionally cause:
* **Gastrointestinal upset:** Nausea, diarrhea, and dyspepsia.
* **Neurological/Psychiatric effects:** Montelukast has a known risk of causing vivid dreams, nightmares, insomnia, agitation, and rarely, suicidal ideation.
* **[[Churg-Strauss Syndrome]] (Eosinophilic granulomatosis with polyangiitis):** A very rare but severe systemic vasculitis. This is usually unmasked in severe asthmatics when the dose of systemic corticosteroids is reduced after initiating an LTRA.
* **Hepatotoxicity:** While rare with LTRAs, it is a prominent and high-yield adverse effect associated with the 5-LOX inhibitor Zileuton. 

---

### Comparison of Leukotriene Modifiers

| Drug Class | Specific Drugs | Mechanism of Action | Key Adverse Effects |
| :--- | :--- | :--- | :--- |
| **Receptor Antagonists** | Montelukast, Zafirlukast, Pranlukast | Competitive blockade of the CysLT1 receptor | Neuropsychiatric symptoms, unmasking of Churg-Strauss syndrome |
| **Synthesis Inhibitors** | Zileuton | Inhibits the enzyme 5-lipoxygenase, halting synthesis of all LTs | Hepatotoxicity (requires LFT monitoring), dyspepsia |

---

### Exam-Ready Mnemonics

**1. To remember the drug names:**
All Leukotriene Receptor Antagonists end with the suffix **-LUKAST** 
* Think: **L**e**UK**otriene **A**ntagoni**ST** = **LUKAST** (Montelukast, Zafirlukast)

**2. To remember the Clinical Uses & Key Side Effect:**
Think of the **ABC**s of Lukasts:
* **A**sthma (Add-on maintenance, Aspirin-induced asthma)
* **B**reathing issues in exercise (Exercise-induced bronchospasm)
* **C**hurg-Strauss Syndrome (Rare side effect/unmasking)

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
