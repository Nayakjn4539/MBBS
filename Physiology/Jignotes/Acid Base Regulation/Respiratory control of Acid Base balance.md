---
status: pending
tags: []
subject: Physiology
topic: Acid Base Regulation
up: 377
---

# Respiratory control of Acid Base balance

### Respiratory Control of Acid-Base Balance

The [[Examination of the Newborn#Respiratory System|respiratory system]] acts as the second line of defense (following chemical buffers) in maintaining the body's acid-base balance. It regulates the pH of the [[extracellular fluid]] by controlling the elimination of volatile acids, primarily carbon dioxide (CO2).

#### Mechanism of CO2 and H+ Dynamics

Cellular metabolism continuously produces large amounts of CO2. The relationship between CO2 and hydrogen ion (H+) concentration in the blood is dictated by the reversible hydration reaction:

**CO2 + H2O ↔ H2CO3 ↔ H+ + HCO3-**

*   **Hyperventilation:** An increase in [[alveolar ventilation]] expels more CO2 from the lungs. This lowers the arterial partial pressure of CO2 (pCO2), shifting the equation to the left. The result is a decrease in H+ concentration and an increase in blood pH (alkalosis).
*   **Hypoventilation:** A decrease in alveolar ventilation causes retention of CO2 in the blood. This raises arterial pCO2, shifting the equation to the right. The result is an increase in H+ concentration and a decrease in blood pH (acidosis).

#### Chemoreceptor Regulation

The respiratory center in the medulla oblongata adjusts the rate and depth of breathing based on feedback from specific sensor cells called [[chemoreceptors]].

*   **[[Central Chemoreceptors]]**: Located near the ventral surface of the medulla, these are the primary regulators of the respiratory drive. They are highly sensitive to changes in the pH of the [[cerebrospinal fluid]] (Organization Of Nervous System). 
    *   While H+ cannot easily cross the Blood-Brain Barrier, CO2 diffuses across it rapidly.
    *   Once in the CSF, CO2 undergoes hydration to form carbonic acid (H2CO3), which dissociates into H+ and bicarbonate (HCO3-).
    *   The newly generated H+ directly stimulates the central chemoreceptors, which signal the respiratory center to increase ventilation, thereby blowing off excess CO2 and normalizing the pH.
*   **[[Peripheral Chemoreceptors]]**: Located in the carotid bodies and aortic bodies, these respond to changes in arterial pCO2, H+, and pO2. An increase in blood H+ (acidemia) will directly stimulate the peripheral chemoreceptors to increase respiratory drive.

> [!warning] Diagram Alert
> Flowchart illustrating the negative feedback loop of respiratory acid-base control: Increased arterial pCO2 -> Diffusion across blood-brain barrier -> Decreased CSF pH -> Stimulation of central chemoreceptors -> Stimulation of respiratory center -> Increased ventilation -> Decreased pCO2 -> Normalization of pH

#### Respiratory Compensation for Metabolic Acid-Base Disorders

The respiratory system provides a rapid compensatory response (within minutes to hours) to correct blood pH derangements caused by non-respiratory (metabolic) factors.

##### Metabolic Acidosis
*   **Trigger:** Accumulation of fixed acids (e.g., [[ketone bodies]] in [[diabetic ketoacidosis]], lactic acid) or loss of bicarbonate.
*   **Mechanism:** The elevated H+ concentration stimulates both central and peripheral chemoreceptors.
*   **Response:** Profound respiratory stimulation occurs, manifesting as deep and rapid breathing known as **[[Kussmaul breathing]]**.
*   **Result:** This intense hyperventilation "blows off" CO2, lowering alveolar and arterial pCO2. The removal of CO2 pulls H+ out of solution, producing a compensatory rise in blood pH toward normal.

##### Metabolic Alkalosis
*   **Trigger:** Accumulation of base or loss of acid (e.g., protracted vomiting leading to loss of gastric HCl).
*   **Mechanism:** The decreased H+ concentration removes the stimulatory drive on the chemoreceptors.
*   **Response:** Ventilation is depressed (hypoventilation).
*   **Result:** Decreased breathing retains CO2 in the body, causing arterial pCO2 to rise. The retained CO2 generates more H+, compensating for the alkalosis and bringing the pH down toward normal.

### Summary of Respiratory Compensations

| Primary Disorder | Primary Chemical Alteration | Respiratory Compensation | Resulting Effect on pCO2 |
| :--- | :--- | :--- | :--- |
| **Metabolic Acidosis** | ↑ H+, ↓ HCO3- | Hyperventilation (Kussmaul breathing) | ↓ pCO2 |
| **Metabolic Alkalosis** | ↓ H+, ↑ HCO3- | Hypoventilation | ↑ pCO2 |

> **Mnemonic:** 
> To remember the conditions that can trigger the intense hyperventilation of Kussmaul breathing, remember **MUDPILES**:
> **M**ethanol
> **U**remia
> **D**iabetic Ketoacidosis (DKA)
> **P**araldehyde / Propylene glycol
> **I**nfection / Iron / Isoniazid
> **L**actic acidosis
> **E**thylene glycol
> **S**alicylates (late phase)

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
