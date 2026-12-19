---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1509
---

# Ketys method

### Kety's Method for Measuring Cerebral Blood Flow

**Kety's method** is a widely studied indirect technique used to estimate Cerebral Blood Flow (CBF) in humans. It relies on the quantitative measurement of an inert gas uptake by the brain tissue to calculate overall perfusion.

#### Principle
The method is fundamentally based on the [[Fick Principle]], which states that the amount of a substance taken up by an organ (or the whole body) per unit of time is equal to the arteriovenous concentration difference of that substance times the blood flow. 

In Kety's method, the indicator substance used is [[Nitrous Oxide]] (N2O), an inert gas that freely diffuses across the Blood-Brain Barrier and distributes into the brain tissue according to its partition coefficient.

#### Procedure
The procedure is conducted over a standardized timeframe to allow the gas to equilibrate within the brain tissue:
1. **Inhalation:** The subject is made to continuously inhale a gas mixture containing **15% Nitrous Oxide** for exactly **10 minutes**.
2. **Arterial Sampling:** Arterial blood samples are continuously drawn from any convenient peripheral artery to measure the arterial concentration of N2O.
3. **Venous Sampling:** Simultaneously, venous blood samples are collected from the internal jugular bulb (which directly receives the venous effluent from the brain) to measure the venous concentration of N2O.
4. **Equilibration:** The concentration of N2O is monitored until the gas is fully distributed in the brain tissue. 

> [!warning] Diagram Alert
> A schematic showing a patient inhaling N2O gas, with simultaneous blood sampling lines from a peripheral artery and the internal jugular bulb, leading into a calculation node for Fick's equation.

#### Formula and Calculation
The total Cerebral Blood Flow is calculated using the averaged arteriovenous difference of the inhaled gas:

**CBF = [Amount of N2O taken up by brain tissue per minute × 100] / [A-V difference of N2O concentration]**

Alternatively expressed as:
**CBF = Qx / ([Ax] - [Vx])**
*Where:*
*   **Qx** = Total amount of N2O taken up by the brain.
*   **[Ax]** = Arterial concentration of N2O.
*   **[Vx]** = Venous concentration of N2O.

#### Normal Values Derived from Kety's Method
Applying Kety's method reveals the following normal physiological values for an adult:
*   **Average CBF:** ~54 mL / 100 g of brain tissue / minute.
*   **Total CBF:** ~750 mL / minute (assuming an average brain weight of 1400 g).
*   **Cardiac Output Fraction:** The brain receives approximately **15%** of the total resting [[cardiac output]], despite accounting for only 2% of total body weight.

#### Advantages and Limitations

| Feature | Description |
| :--- | :--- |
| **Advantage** | Provides a highly accurate assessment of **global/average Cerebral Blood Flow** across the entire brain. |
| **Limitation (Regional Flow)** | Does not provide any information regarding **regional differences** in blood flow (e.g., changes during focal motor or cognitive tasks). |
| **Limitation (Ischemia)** | Cannot accurately measure flow in patients with severe localized [[Acute Limb ischemia\|ischemia]] or [[Stroke and Rheumatic Heart Disease\|stroke]]. If blood flow to a specific portion of the brain is fully occluded, that nonperfused area does not take up any N2O. Thus, the measured total flow reflects *only* the healthy, perfused parts of the brain and remains falsely "normal." |
| **Limitation (Time)** | The test requires 10 minutes of steady-state inhalation, making it unsuitable for detecting rapid, minute-to-minute changes in CBF. |

#### Application to Other Organs
While famously used for the brain, the exact same modified Fick Principle using Nitrous Oxide inhalation can be applied to measure Coronary Blood Flow.
*   **Modification:** Instead of the internal jugular bulb, the venous sample is collected from the coronary sinus via a cardiac catheter.

#### Mnemonic for Kety's Method Procedure
To remember the core components of the method, use **"KETY"**:
*   **K**eep inhaling 15% N2O for 10 minutes.
*   **E**xtract blood simultaneously (Arterial + Jugular bulb).
*   **T**rack the A-V concentration difference.
*   **Y**ield overall global Cerebral Blood Flow.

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
