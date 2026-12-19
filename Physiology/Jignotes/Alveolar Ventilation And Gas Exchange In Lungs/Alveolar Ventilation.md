---
status: pending
tags: []
subject: Physiology
topic: Alveolar Ventilation And Gas Exchange In Lungs
up: 542
---
# Alveolar Ventilation

## Definition and Core Concepts
**Alveolar ventilation ($V_A$)** is defined as the volume of fresh inspired air that successfully reaches the [[alveoli]] (and other respiratory zones) and actively participates in gas exchange per minute. It is one of the most crucial parameters in respiratory physiology because it directly determines the partial pressures of oxygen ($P_AO_2$) and carbon dioxide ($P_ACO_2$) in the alveoli.

It must be distinguished from **pulmonary ventilation** (or respiratory minute volume), which is the *total* volume of air moving into and out of the entire respiratory system per minute. Because of the presence of the [[anatomical dead space]], not all inspired air reaches the gas-exchanging units.

### The Alveolar Ventilation Equation
Alveolar ventilation is calculated by subtracting the dead space volume from the tidal volume and multiplying by the respiratory rate:

**$V_A = (V_T - V_D) \times f$**

*   **$V_A$** = Alveolar ventilation (ml/min)
*   **$V_T$** = Tidal volume (normally ~500 ml)
*   **$V_D$** = Dead space volume (normally ~150 ml)
*   **$f$** = Respiratory frequency or rate (normally ~12 breaths/min)

*Normal Calculation:*
$V_A = (500\text{ ml} - 150\text{ ml}) \times 12\text{ breaths/min} = 4200\text{ ml/min}$ (or 4.2 L/min).

---

## The Concept of Dead Space
To fully understand alveolar ventilation, it is essential to understand the regions where gas exchange does *not* occur, collectively termed the dead space.

### 1. Anatomical Dead Space (ANDS)
*   **Definition:** The volume of air contained within the conducting airways (nose, pharynx, trachea, bronchi, and terminal bronchioles) where no gas exchange takes place. 
*   **Normal Volume:** Approximately 150 ml in an adult (roughly equal to body weight in pounds).
*   **Measurement:** Clinically measured using the **single-breath nitrogen technique** (Fowler's method).
> [!warning] Diagram Alert
> single-breath nitrogen washout curve showing phases of expiration for measuring anatomical dead space

### 2. Alveolar Dead Space (ALDS)
*   **Definition:** The volume of air entering alveoli that are ventilated but *poorly or completely unperfused* by pulmonary capillary blood flow. In a healthy lung, this value is negligible. In disease states (e.g., [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]]), this space increases significantly.

### 3. [[Physiological Dead Space]]
*   **Definition:** The total volume of inhaled air that does not participate in gas exchange. 
*   **Formula:** Physiological dead space = Anatomical dead space + Alveolar dead space.
*   **Measurement:** Calculated using **Bohr's equation**, which compares the partial pressure of $CO_2$ in arterial blood ($P_aCO_2$) to that in mixed expired air ($P_ECO_2$).

> **Mnemonic for Dead Space:**
> **PAD** 
> **P**hysiological dead space = **A**natomical dead space + **D**ead alveolar space 

---

## Effect of Breathing Patterns on Alveolar Ventilation
The depth and rate of breathing profoundly impact alveolar ventilation. Rapid, shallow breathing heavily ventilates the dead space but provides very little fresh air to the alveoli, whereas slow, deep breathing maximizes alveolar ventilation even if the total pulmonary ventilation (minute volume) is identical.

| Breathing Pattern | Tidal Volume (ml) | Respiratory Rate (per min) | Pulmonary Ventilation (ml/min) | Alveolar Ventilation (ml/min) |
| :--- | :--- | :--- | :--- | :--- |
| **Normal** | 500 | 12 | $500 \times 12 = 6000$ | $(500 - 150) \times 12 = 4200$ |
| **Rapid & Shallow** | 200 | 30 | $200 \times 30 = 6000$ | $(200 - 150) \times 30 = 1500$ |
| **Slow & Deep** | 600 | 10 | $600 \times 10 = 6000$ | $(600 - 150) \times 10 = 4500$ |

*Note: In the rapid/shallow scenario, much of the respiratory effort is wasted on simply moving air back and forth within the anatomical dead space.*

---

## Alveolar Gas Pressures and Ventilation
Alveolar ventilation dictates the partial pressures of alveolar gases. The body continually absorbs $O_2$ and produces $CO_2$.

### 1. Alveolar Carbon Dioxide ($P_ACO_2$)
There is a strict **inverse relationship** between alveolar ventilation and $P_ACO_2$. 
*   If $V_A$ doubles, $P_ACO_2$ decreases by 50% (hyperventilation).
*   If $V_A$ is halved, $P_ACO_2$ doubles (hypoventilation).
> [!warning] Diagram Alert
> inverse relationship graph between alveolar ventilation and alveolar carbon dioxide partial pressure

### 2. Alveolar Gas Equation
The alveolar partial pressure of oxygen ($P_AO_2$) can be calculated using the alveolar gas equation, which factors in inspired oxygen, alveolar $CO_2$, and the respiratory quotient ($R$).
**$P_AO_2 = P_iO_2 - \frac{P_ACO_2}{R}$**
*   **$P_iO_2$**: Partial pressure of inspired oxygen (typically 150 mm Hg at sea level after humidification).
*   **$P_ACO_2$**: Partial pressure of alveolar carbon dioxide (typically 40 mm Hg).
*   **$R$**: Respiratory quotient (normally 0.8).
*   *Normal Calculation:* $P_AO_2 = 150 - (40 / 0.8) = 150 - 50 = 100\text{ mm Hg}$.

---

## Regional Differences in Alveolar Ventilation
Ventilation is not distributed completely uniformly throughout the lungs due to the effects of gravity and pleural pressure gradients.

1. **At the Lung Base:** The [[intrapleural pressure]] is less negative than at the apex. Alveoli are smaller at rest (lower volume) but have greater compliance, meaning they expand more during inspiration. Therefore, **ventilation is greater at the lung base**.
2. **At the Lung Apex:** Alveoli are already somewhat distended at rest and have lower compliance. Therefore, they receive less of the inspired tidal volume.
3. **[[Ventilation-perfusion ratio]] ($V/Q$):** While both ventilation and perfusion are highest at the base and lowest at the apex, perfusion drops off much more steeply toward the apex. Consequently, the **$V/Q$ ratio is high at the apex** (relative over-ventilation) and **low at the base** (relative over-perfusion).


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
