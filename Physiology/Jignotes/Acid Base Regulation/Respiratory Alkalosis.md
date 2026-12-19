---
status: pending
tags: []
subject: Physiology
topic: Acid Base Regulation
up: 383
---

# Respiratory Alkalosis

**Definition**
Respiratory Alkalosis is an acid-base disorder characterized by a primary decrease in arterial PCO2 (hypocapnia) resulting in an elevated [[Acid Base Equillibrium|blood pH]] (greater than 7.45). It is exclusively caused by alveolar hyperventilation, which washes out carbon dioxide from the [[Anantomical development of lungs\|lungs]] faster than it is produced by [[cellular metabolism]].

**Etiology (Causes)**
Any condition that directly or reflexively stimulates the respiratory center in the medulla or forcefully induces hyperventilation can cause respiratory alkalosis.
*   **[[Hypoxia]]:** Ascent to high altitude, [[Pulmonary Embolism   (Concept chapter Lung)\|pulmonary embolism]], severe anemia, or profound [[Postural Hypotension|hypotension]].
*   **[[Central Nervous System]] Stimulation:** Head trauma, brain tumor, [[Rabies|encephalitis]], meningitis, or cerebrovascular accidents (strokes).
*   **Psychogenic Causes:** Anxiety, panic attacks, and hysteria (often termed hysteric hyperpnea).
*   **Drugs and Toxins:** Early stage of [[Salicylate poisoning and Management#Salicylate Poisoning|salicylate poisoning]] (aspirin toxicity) directly stimulates the respiratory control center.
*   **Iatrogenic:** Excessive tidal volume or respiratory rate in patients on a mechanical ventilator.

*Mnemonic for Causes of Respiratory Alkalosis: **CHAMPS***
*   **C**NS disorders
*   **H**ypoxia / High altitude
*   **A**nxiety / Asthma (early)
*   **M**echanical ventilation
*   **P**ulmonary embolism
*   **S**alicylates

**Pathophysiology and Clinical Features**
The rapid drop in PCO2 and rise in blood pH lead to prominent systemic and metabolic changes:
*   **[[Hypocalcemic Tetany]]:** As blood pH rises (alkalemia), [[Chemical acid-base buffer systems|hydrogen ions]] detach from [[plasma proteins]] (such as [[albumin]]) to buffer the alkalosis. The newly freed negative charges on these proteins rapidly bind to free ionized calcium, causing acute [[hypocalcemia]]. This leads to increased neuronal excitability, muscle twitches, carpopedal spasm, and overt tetany.
*   **Cerebral Vasoconstriction:** Carbon dioxide is a potent cerebral vasodilator. A sudden decrease in PCO2 triggers profound cerebral vasoconstriction, restricting cerebral blood flow. This manifests as dizziness, confusion, lightheadedness, and occasionally [[syncope]].

> [!warning] Diagram Alert
> flowchart showing the sequence of hyperventilation leading to decreased PCO2, elevated pH, plasma protein buffering, and subsequent hypocalcemia and tetany

**Compensatory Mechanisms**
Because the respiratory system is the source of the disturbance, compensation relies entirely on the kidneys. Renal compensation begins quickly but takes hours to days to reach maximum effectiveness.
*   **Mechanism:** The renal tubules respond to the alkalemia by decreasing renal H+ secretion, reducing ammonium production, and diminishing the reabsorption of filtered bicarbonate.
*   **Net Result:** Increased urinary excretion of bicarbonate (producing alkaline urine), which gradually lowers plasma bicarbonate concentration, pulling the blood pH back toward normal limits.

**Arterial Blood Gas (ABG) Findings**
The severity and chronicity of the disorder dictate the specific ABG profile.

| Phase | Blood pH | Arterial PCO2 | Plasma Bicarbonate |
| :--- | :--- | :--- | :--- |
| **Uncompensated (Acute)** | Increased (> 7.45) | Decreased (< 35 mm Hg) | Normal (~ 24 mEq/L) |
| **Compensated (Chronic)** | High-Normal or slightly elevated | Decreased (< 35 mm Hg) | Decreased (< 22 mEq/L) |

**Expected Renal Compensation Rates**
*   **Acute Phase:** For every 10 mm Hg decrease in PCO2, the plasma bicarbonate decreases by 1 to 2 mEq/L.
*   **Chronic Phase:** For every 10 mm Hg decrease in PCO2, the plasma bicarbonate decreases by 3 to 4 mEq/L.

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
