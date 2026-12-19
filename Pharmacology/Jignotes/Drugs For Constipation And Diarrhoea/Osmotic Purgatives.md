---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 847
---

# Osmotic Purgatives

Osmotic purgatives (or osmotic laxatives) are a major class of medications used in the management of [[constipation]] and for bowel clearance. These agents contain poorly absorbed or non-absorbable compounds that draw and retain water in the intestinal lumen via osmotic pressure.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of osmotic purgatives, showing water retention in the gut lumen, subsequent bowel distension, and the triggering of reflex peristalsis.

#### Mechanism of Action
1. **Osmotic Gradient:** The non-absorbable solutes remain in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], creating a hyperosmolar environment.
2. **Water Retention:** This gradient draws water from the intestinal mucosa into the gut lumen, or prevents the absorption of water already present.
3. **Bowel Distension:** The increased volume of intraluminal fluid stretches the colon wall.
4. **Peristalsis Stimulation:** Mechanical distension triggers reflex [[peristalsis]], leading to softer, easier-to-pass stools. 

#### Classification and Examples

*Mnemonic to remember the examples of Osmotic Purgatives:* **"Please Let Stools Move Safely"**
*   **P** = Polyethylene glycol (PEG)
*   **L** = [[Lactulose]]
*   **S** = Sorbitol
*   **M** = Magnesium salts ([[Magnesium sulfate]], [[Magnesium hydroxide]])
*   **S** = Sodium salts ([[Sodium phosphate]], Sodium sulfate)

### Detailed Pharmacology of Specific Agents

#### 1. Nondigestible Sugars and Alcohols
Includes **Lactulose** and **Sorbitol**.

*   **Lactulose**:
    *   **Nature:** A synthetic disaccharide (fructose + galactose) that is not hydrolyzed by human intestinal enzymes.
    *   **Mechanism:** Passes unchanged into the colon, where it is fermented by colonic bacteria into short-chain fatty acids (e.g., [[Lactic Acid Formation|lactic acid]], acetic acid). This fermentation increases the osmotic load and lowers the colonic pH.
    *   **Role in Hepatic Encephalopathy:** The acidic environment created by lactulose fermentation converts absorbable [[ammonia]] ($NH_3$) into non-absorbable ammonium ion ($NH_4^+$). This "ion trapping" prevents ammonia from entering the systemic circulation and promotes its excretion in feces.
    *   **Side Effects:** Flatulence, abdominal discomfort, bloating, and cramps are common due to bacterial gas production.
*   **Sorbitol**: An unabsorbed sugar alcohol with a similar osmotic mechanism and side effect profile to lactulose, often used as a cheaper alternative.

#### 2. Polyethylene Glycol (PEG)
*   **Nature:** A long-chain, non-absorbable, inert polymer.
*   **Mechanism:** Binds water osmotically to maintain stool hydration and volume. 
*   **Clinical Application:** Frequently formulated with electrolytes as a balanced solution for whole bowel irrigation prior to colonoscopy, radiological procedures, or gastrointestinal surgeries. It is also highly effective for idiopathic chronic constipation.
*   **Advantage:** Unlike saline purgatives, PEG solutions are designed to be isotonic, causing minimal fluid and electrolyte imbalance.

#### 3. Saline Purgatives
Includes **Magnesium sulfate**, **Magnesium hydroxide** (Milk of Magnesia), **Sodium phosphate**, and **Sodium sulfate**.

*   **Mechanism:** Unabsorbed inorganic anions and cations exert a strong and rapid osmotic effect, drawing a large volume of fluid into the gut, leading to prompt watery evacuation.
*   **Clinical Application:** Used for rapid bowel clearance (e.g., in [[food poisoning]], to flush out unabsorbed poisons, or as pre-operative preparation).
*   **Contraindications:** 
    *   Magnesium salts must be strictly avoided in patients with [[Acute renal failure|renal failure]] due to the risk of life-threatening magnesium toxicity (hypermagnesemia).
    *   Sodium phosphate can cause hyperphosphatemia and [[hypocalcemia]] and is contraindicated in elderly patients or those with renal impairment.

### Clinical Indications
*   **Chronic Constipation**: First-line treatment for functional and chronic constipation.
*   **Opioid-induced Constipation**: Used when stool softening and increased transit are required.
*   **Hepatic Encephalopathy**: Exclusively Lactulose.
*   **Bowel Cleansing**: Pre-procedural preparation for colonoscopy, barium enemas, or surgery (predominantly PEG and saline purgatives).
*   **Drug Poisoning**: To hasten the elimination of unabsorbed toxins from the gut (e.g., using Magnesium sulfate).

### Summary of Adverse Effects
*   [[Metabolic Acidosis|Dehydration]] and excessive fluid loss.
*   Electrolyte imbalance (hypermagnesemia, hyperphosphatemia, hypokalemia) – highly relevant with saline purgatives.
*   Abdominal discomfort, cramps, and significant flatulence – highly relevant with nondigestible sugars like lactulose.
*   Risk of exacerbating [[heart failure]] or [[Hemodynamic Pulmonary Edema|pulmonary edema]] if sodium-containing saline purgatives are used due to potential sodium absorption.

### Comparison of Osmotic Purgatives

| Drug Class | Examples | Onset of Action | Key Clinical Uses | Specific Adverse Effects |
| :--- | :--- | :--- | :--- | :--- |
| **Nondigestible Sugars** | Lactulose, Sorbitol | 24 - 48 hours | Chronic constipation, Hepatic encephalopathy | Flatulence, Abdominal discomfort |
| **Macrogols** | Polyethylene glycol | 1 - 3 days (low dose); 1 - 4 hours (high dose lavage) | Bowel cleansing, Idiopathic chronic constipation | Nausea, bloating (minimal electrolyte shifts) |
| **Saline Purgatives** | Magnesium sulfate, Sodium phosphate | 1 - 3 hours | Rapid bowel evacuation, Drug poisoning | Electrolyte imbalance, Magnesium toxicity in renal failure |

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
