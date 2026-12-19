---
status: pending
tags: []
subject: Anesthesia
topic: Medical Gases And Supply Systems
up: 42
---

# Methoxyflurane

# Methoxyflurane: Comprehensive Overview

### Historical Context and Current Status
Methoxyflurane is a highly potent, halogenated ether that was introduced into clinical practice in 1960. While it was widely used in North American anesthesia practice for many years, it has largely been rendered obsolete for general anesthesia due to its severe dose-related nephrotoxicity. Today, it is no longer used for general anesthesia in the United States, though it is still utilized in some countries in sub-anesthetic doses via specialized inhalers for trauma and procedural analgesia.

### Physical and Pharmacological Properties
Methoxyflurane possesses several unique extremes in its pharmacokinetic profile, making it a classic "anchor point" when comparing the properties of volatile anesthetics. 

*   **Potency:** It is the **most potent** inhalational anesthetic ever used in clinical practice, characterized by the lowest Minimum Alveolar Concentration (MAC).
*   **Solubility:** It possesses the highest blood/gas partition coefficient, leading to the **slowest induction and recovery** times among all volatile agents.
*   **Vapor Pressure:** It has a very low vapor pressure (22.5 mm Hg at 20°C) and a high boiling point.
*   **Equipment Interaction:** It is highly soluble in the rubber tubing and plastics (like polyvinyl chloride) of closed anesthesia circuits, creating a reservoir effect that further delays recovery.

### Summary of Key Properties

| Property | Value / Clinical Implication |
| :--- | :--- |
| **MAC (Minimum Alveolar Concentration)** | <ul><li>**0.16%**</li><li>*Significance:* Extremely high lipid solubility; it is the most potent inhalational agent.</li></ul> |
| **Blood/Gas Partition Coefficient** | <ul><li>**11 to 15**</li><li>*Significance:* Massive blood solubility leads to the slowest induction and the most delayed recovery.</li></ul> |
| **Metabolism Rate** | <ul><li>**50% to 70%**</li><li>*Significance:* The most extensively metabolized volatile anesthetic (catalyzed by Cytochrome P-450).</li></ul> |
| **Vapor Pressure (at 20°C)** | <ul><li>**22.5 mm Hg**</li><li>*Significance:* Very low volatility at room temperature compared to modern agents.</li></ul> |

### Pathophysiology of Methoxyflurane Toxicity
The most critical clinical knowledge regarding methoxyflurane relates to its profound organ toxicity, which ultimately led to its removal from routine anesthetic practice.

#### Nephrotoxicity (High-Output Renal Failure)
The extensive hepatic metabolism of methoxyflurane (up to 50-70%) via O-demethylation by Cytochrome P-450 enzymes yields highly toxic end products. 

*   **Toxic Metabolites:** The breakdown produces high levels of **inorganic fluoride (F-)**, **dichloroacetic acid**, and **oxalic acid**. 
*   **Toxicity Threshold:** Nephrotoxicity classically occurs when serum inorganic fluoride levels exceed **50 µmol/L**. Methoxyflurane easily produces levels of 50–80 µmol/L after 2.5 to 3.0 MAC-hours.
*   **Clinical Presentation:** The hallmark of methoxyflurane toxicity is a **vasopressin-resistant, high-output (polyuric) acute renal failure**. 
*   **Mechanism:** The fluoride ions directly injure the renal collecting ducts, interfering with the action of Antidiuretic Hormone (ADH/Vasopressin) and impairing the kidney's ability to concentrate urine. This leads to massive diuresis, dehydration, hypernatremia, and ultimately renal failure.

#### Hepatotoxicity
While less famous than its nephrotoxicity, methoxyflurane's metabolism also produces trifluoroacetylated liver proteins. These act as neoantigens that can trigger an immune-mediated hepatotoxicity (similar to "halothane hepatitis").

### Memory Aid: The "METHOXY" Mnemonic
To easily recall the extreme characteristics and complications of methoxyflurane for exams, use the **METHOXY** mnemonic:

*   **M** – **M**ost potent inhalational agent (MAC 0.16%).
*   **E** – **E**xtensive metabolism (50-70%, the highest of all agents).
*   **T** – **T**ubing absorption (highly soluble in rubber and plastic circuits).
*   **H** – **H**igh-output (polyuric) renal failure.
*   **O** – **O**xalic acid & fl**O**uoride ions (the toxic metabolites causing kidney damage).
*   **X** – **X**-tremely slow induction and recovery (Blood:Gas coefficient 11-15).
*   **Y** – **Y**ields Vasopressin-resistance (the mechanism of the polyuria).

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
