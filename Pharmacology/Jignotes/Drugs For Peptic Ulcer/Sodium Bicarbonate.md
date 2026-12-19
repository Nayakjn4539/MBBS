---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 773
---

# Sodium Bicarbonate

### Overview
Sodium bicarbonate (NaHCO3) is classified as a systemic antacid utilized in the pharmacological management of [[peptic ulcer disease]] and hyperacidity. Unlike most traditional antacids, it is readily absorbed into the systemic circulation, which drastically limits its long-term utility in routine gastrointestinal therapy. 

### Mechanism of Action
As a basic substance, sodium bicarbonate acts directly in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] to chemically neutralize existing gastric acid. 
*   **pH Elevation:** It rapidly raises the pH of gastric contents. 
*   **Pepsin Inhibition:** By elevating the gastric pH above 4, it indirectly reduces peptic activity, as the proteolytic enzyme [[pepsin]] requires a highly acidic environment to remain active. 

> [!warning] Diagram Alert
> mechanism of antacid action neutralizing gastric acid and raising ph

### Pharmacokinetics & Properties
*   **Onset and Duration:** It provides highly rapid symptomatic relief, but its duration of action is remarkably short-lived. When administered on an empty stomach, the antacid effect typically lasts only 30 to 60 minutes.
*   **Absorption:** Undergoes significant systemic absorption from the gut. 

### Therapeutic Uses
While its use as a primary agent for peptic ulcer has largely been superseded by proton-pump inhibitors and H2-receptor blockers, sodium bicarbonate still retains specific clinical indications:
1.  **Gastrointestinal Relief:** Used occasionally in combination with other antacids for short-term relief of peptic ulcer symptoms and hyperacidity.
2.  **Toxicology and Poisoning:** Used for forced alkaline diuresis to alkalinize the urine, facilitating the excretion of acidic drugs (such as [[Aspirin (Acetyl Salicylic Acid)|salicylates]], [[phenobarbitone]], and [[methotrexate]]). It is also the specific antidote for tricyclic antidepressant toxicity to manage [[metabolic acidosis]] and reverse sodium channel blockade. 
3.  **Metabolic Acidosis:** Administered intravenously to treat severe metabolic acidosis.

### Adverse Effects & Contraindications
Due to its chemical properties and systemic absorption, sodium bicarbonate carries significant side effects that make it not recommended for routine or long-term peptic ulcer management. 

*   **Acid-Base Imbalance:** Systemic absorption easily produces transient [[metabolic alkalosis]].
*   **Cardiovascular Strain:** It delivers a significant sodium load to the body. This sodium retention can be dangerous and is contraindicated in patients with [[Systemic hypertension\|hypertension]], [[Heart failure|congestive heart failure]], or renal impairment.
*   **Gas Formation:** It reacts with [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]] in the stomach to liberate carbon dioxide. This bubbling effect causes eructation (belching) and gastric distension. 

***

### Mnemonic for Sodium Bicarbonate Limitations
Remember the acronym **SODA** for the drawbacks of this drug in peptic ulcer therapy:
*   **S** - **S**ystemic absorption (leads to metabolic alkalosis).
*   **O** - **O**verload of Sodium (significant sodium load worsens heart failure).
*   **D** - **D**uration is short (only 30-60 minutes on an empty stomach).
*   **A** - **A**void long-term use (not recommended compared to non-systemic alternatives).

***

### Comparison of Antacid Types

| Feature | Systemic Antacids (e.g., Sodium Bicarbonate) | Non-systemic Antacids (e.g., Aluminum hydroxide, [[Magnesium hydroxide]]) |
| :--- | :--- | :--- |
| **Systemic Absorption** | High | Poor / Minimal |
| **Risk of Alkalosis** | High risk of metabolic alkalosis | Very low risk |
| **Sodium Content** | Delivers significant sodium load | Generally low to absent |
| **Clinical Recommendation** | Not recommended for routine use | Preferred for routine symptomatic management |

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
