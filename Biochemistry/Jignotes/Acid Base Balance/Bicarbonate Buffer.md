---
status: pending
tags: []
subject: Biochemistry
topic: Acid Base Balance
up: 626
---
# Bicarbonate Buffer

### [[Bicarbonate Buffer|Bicarbonate Buffer System]]

The bicarbonate buffer system is the most important and predominant buffer system in the [[extracellular fluid]] (ECF), particularly in the [[Blood|blood plasma]]. It accounts for approximately 65% of the buffering capacity in plasma and 40% of the total buffering action in the human body.

#### Composition
It consists of a mixture of a weak acid and its salt with a strong base:
*   **Acid component:** Carbonic acid ($H_2CO_3$), which acts as the proton donor.
*   **Base component:** [[Sodium bicarbonate]] ($NaHCO_3$), which dissociates to provide the bicarbonate ion ($HCO_3^-$), acting as the proton acceptor.

#### Normal Values and Parameters
| Parameter | Normal Reference Value |
| :--- | :--- |
| **Blood pH** | 7.4 (Range: 7.35-7.45) |
| **pKa of Carbonic acid** | 6.1 |
| **Plasma [[Bicarbonate Buffer\|Bicarbonate]] ($HCO_3^-$)** | 24 mmol/L (Range: 22-26 mmol/L) |
| **Arterial $pCO_2$** | 40 mm Hg |
| **Plasma Carbonic acid ($H_2CO_3$)** | 1.2 mmol/L (Calculated as $pCO_2 \times 0.03$) |

#### The Henderson-Hasselbalch Equation and the 20:1 Ratio
The relationship between pH, pKa, and the concentrations of the buffer components is defined by the Henderson-Hasselbalch equation.

**Equation:**
$pH = pKa + \log \frac{[Base]}{[Acid]}$

**Application in the Bicarbonate Buffer System:**
$pH = pKa + \log \frac{[HCO_3^-]}{[H_2CO_3]}$
$7.4 = 6.1 + \log \frac{24}{1.2}$
$7.4 = 6.1 + \log 20$
$7.4 = 6.1 + 1.3$
$pH = 7.4$

*   At a normal physiological pH of 7.4, the ratio of bicarbonate to carbonic acid is exactly **20:1**.
*   This high ratio ensures a vast reserve of base to neutralize the continuous production of acids in the body.

#### Mechanism of Action
The buffer immediately mitigates drastic shifts in hydrogen ion ($H^+$) concentration:
*   **Buffering Strong Acids:** When a strong, non-volatile acid (e.g., [[Lactic Acid Formation|lactic acid]], [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]], or sulfuric acid) enters the extracellular fluid, it reacts with the salt component (sodium bicarbonate).
    *   *Reaction:* $Lactic\ Acid + NaHCO_3 \rightarrow Sodium\ Lactate + H_2CO_3$
    *   The strong acid is converted into a weak, volatile acid (carbonic acid), which subsequently dissociates into $H_2O$ and $CO_2$. The carbon dioxide is rapidly exhaled by the [[Anantomical development of lungs|lungs]].
*   **Buffering Strong Bases:** When a strong alkali (e.g., $NaOH$) enters the system, it reacts with the acid component (carbonic acid).
    *   *Reaction:* $NaOH + H_2CO_3 \rightarrow NaHCO_3 + H_2O$
    *   The strong base is converted into a weak base (sodium bicarbonate) and water, minimizing the rise in pH.

> [!warning] Diagram Alert
> chemical equations showing the bicarbonate buffer system neutralizing strong acids and strong bases alongside its connection to pulmonary exhalation of carbon dioxide

#### The Concept of Alkali Reserve
*   The alkali reserve refers strictly to the concentration of bicarbonate ($HCO_3^-$) in the blood plasma that is available to neutralize strong, non-volatile acids.
*   Because the ratio of base to acid is 20:1, the body possesses a massive alkali reserve to combat the natural acidic byproducts of metabolism. Depletion of this reserve leads to [[metabolic acidosis]].

#### Why is it the Most Important Buffer System?
Even though its pKa (6.1) is far from the physiological blood pH (7.4)â€”making it theoretically a weak chemical bufferâ€”it is the most crucial physiological buffer because it is an **open system** under strict dual physiological control:

| Regulating Organ | Component Regulated | Mechanism of Action |
| :--- | :--- | :--- |
| **Lungs** | Carbonic acid ($H_2CO_3$) | Controls the acid component by exhaling carbon dioxide ($CO_2$). Serves as the *second line of defense* (rapid respiratory regulation). |
| **Kidneys** | Bicarbonate ($HCO_3^-$) | Controls the base component by reabsorbing filtered $HCO_3^-$, excreting $H^+$, and generating new $HCO_3^-$. Serves as the *third line of defense* (slow but permanent renal regulation). |

#### Advantages vs. Disadvantages
*   **Advantages:**
    1.  Present in extremely high concentrations in the extracellular fluid.
    2.  Produces $H_2CO_3$, which is volatile and easily eliminated as $CO_2$ via ventilation.
    3.  Components are dynamically and independently regulated by the lungs and kidneys.
*   **Disadvantages:**
    1.  As a strict chemical buffer, it is technically less efficient because its pKa is 1.3 units away from the physiological pH of 7.4 (a buffer is maximally effective when its pKa equals the target pH).

> **Mnemonic:** To remember which organ regulates which component of the bicarbonate buffer system:
> **"K-B-L-A"** 
> **K**idneys = **B**ase (bicarbonate)
> **L**ungs = **A**cid (carbonic acid via $CO_2$)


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
