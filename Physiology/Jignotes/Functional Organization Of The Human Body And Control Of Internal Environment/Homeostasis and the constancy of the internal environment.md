---
status: pending
tags: []
  [
    Homeostasis,
    Internal_Environment,
    Extracellular_Fluid,
    Negative_Feedback,
    Positive_Feedback,
    Feed_Forward_Control,
    Adaptive_Control,
    Homeostatic_Compensations,
    Claude_Bernard,
    Walter_Cannon,
  ]
subject: Physiology
topic: Functional Organization Of The Human Body And Control Of Internal Environment
up: 1
---

# Homeostasis and the constancy of the internal environment

### **Concept and Definitions**

`Homeostasis is the central theme for bodily function, defined as the maintenance of constant or static conditions in the internal environment of the body.

- **Claude Bernard**: Coined the term _`milieu intÃ©rieur_ (internal environment).
- **Walter Cannon**: Coined the term _`homeostasis`_.

It represents a state of internal harmony among the body systems, which operate together to restore and maintain the normal state whenever it is disturbed. `Disease is generally considered to be an expression of functional disharmony or a state of disrupted `homeostasis`.

### **The Internal Environment**

About 60% of the total body weight is composed of water, translating to approximately 42 liters in an average adult. This fluid is distributed into two major compartments:

- **`Intracellular fluid (ICF)**: Comprises 28 liters and is present inside the cells.
- **[[Extracellular fluid]] (ECF)**: Comprises 14 liters and is present outside the cells.

The `extracellular fluid` acts as the _`internal environment_ of the body, as it bathes all the cells and facilitates the constant exchange of nutrients and metabolic wastes.

| Feature          | `Extracellular Fluid`                  | `Intracellular Fluid`                   |
| :--------------- | :------------------------------------- | :-------------------------------------- |
| **Volume**       | ~14 Liters (1/3 of total body water)   | ~28 Liters (2/3 of total body water)    |
| **Major Cation** | [[Sodium]]                             | [[Potassium]]                           |
| **Major Anion**  | `Chloride                              | Proteins and Phosphates                 |
| **Comparison**   | Roughly resembles seawater composition | Highly specialized cellular environment |

### **Components of a Homeostatic Control System**

The regulatory mechanisms of the body typically operate via control systems that maintain functional balances. These systems consist of three major components:

1.  **The `Sensor**: Contains receptors that monitor the changes in a specific variable and provide sensory signals regarding the deviations detected.
    - _Example_: `Baroreceptors located in the `carotid sinus and aortic arch detect changes in blood pressure.
2.  **The `Control Center**: Usually located in the [[central nervous system]] (CNS), specifically in the brain, it receives signals from the sensor and commands an appropriate adjustment.
    - _Example_: Medullary cardiovascular centers or the `Adrenal Gland.
3.  **The `Effector**: The target organ that carries out the command of the control center to achieve an effective response and restore the set point.
    - _Example_: The [[blood vessels]] and [[heart]] act as effectors to correct blood pressure deviations.

_Mnemonic to remember the components:_ **S.C.E.** (Sense, Compute, Execute) -> **S**ensor, **C**ontrol Center, **E**ffector.

> [!warning] Diagram Alert
> Flowchart demonstrating the components of a homeostatic control system showing the flow from Sensor to Control Center to Effector in a feedback loop

### **Types of Control Systems**

**1. `Negative Feedback**
This is the most common control system in the human body. When a variable deviates from its set point, the effector initiates a response that opposes or reverses the initial stimulus, eventually bringing the parameter back to normal.

- **[[Blood pressure regulation]]**: A rise in pressure above the set point inhibits the effector organs (vasodilation, decreased heart rate) until pressure drops back to normal.
- **Temperature regulation**: Hypothermia triggers mechanisms like `vasoconstriction and `shivering (to increase heat production), while hyperthermia triggers sweating (to increase heat loss).
- **[[Hormone secretion]]**: An increase in plasma hormone concentration usually inhibits the production of regulating trophic hormones, thereby limiting further secretion.

**2. `Positive Feedback**
In this system, the initial stimulus provokes a response that exaggerates or enhances the stimulus, potentially leading to a vicious cycle. It is rare but physiologically crucial in certain explosive events.

- _Example_: Hodgkin's cycle during an [[action potential]], where the opening of one set of voltage-gated [[Ion channels and pores|sodium channels]] activates the opening of subsequent sets of `sodium channels`, leading to rapid cellular depolarization.

**3. `Feed-Forward Control**
Used for rapid movements where there is not enough time for a nerve signal to travel from the periphery to the brain and back before the movement is completed. The brain anticipates the necessary response and sends a command ahead of time.

**4. `Adaptive Control**
Functioning as a delayed negative feedback mechanism, adaptive control allows the brain to evaluate whether a feed-forward movement was performed correctly. If incorrect, the brain adjusts the feed-forward signals for the next time the movement is required.

### **Disease and Homeostatic Compensations**

`Disease` is often a state of disrupted homeostasis, but homeostatic mechanisms continue to operate to maintain vital functions via `homeostatic compensations.

- These compensations might lead to major deviations from the normal range, creating a trade-off that maintains life in the short term but may cause long-term damage.
- _Example_: In kidney disease, an impaired ability to excrete salt and water results in high blood pressure. This elevated pressure initially acts as a compensatory mechanism to force renal excretion back to normal; however, over prolonged periods, this high blood pressure further damages the `kidneys and other organs.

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
