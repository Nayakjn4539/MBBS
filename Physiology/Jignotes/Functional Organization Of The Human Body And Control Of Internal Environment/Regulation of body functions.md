---
status: pending
tags: []
subject: Physiology
topic: Functional Organization Of The Human Body And Control Of Internal Environment
up: 6
---

# Regulation of Body Functions

### Homeostasis and the Internal Environment
The human body is an intricate organization of trillions of cells that function collectively to sustain life. The ultimate goal of physiological regulation is to maintain homeostasis, which is defined as the maintenance of nearly constant conditions in the internal environment. 
*   **Milieu Interior**: A concept introduced by Claude Bernard referring to the [[extracellular fluid]] (ECF) that bathes the cells.
*   **Homeostasis**: A term coined by Walter Cannon describing the constant physiological state of the body.
*   As long as ideal conditions (such as proper oxygen, glucose, different ions, amino acids, and fatty acids) are maintained in the extracellular fluid, cells continue to live and function appropriately.

### Major Regulatory Systems
The body relies primarily on two major systems to coordinate and regulate its various functions: the [[Examination of the Newborn#Nervous System|nervous system]] and the endocrine system.

| Feature | Nervous System | Endocrine System |
| :--- | :--- | :--- |
| **Primary Function** | Controls rapid and precise responses, such as muscle contraction and secretory events. | Regulates metabolic functions, cellular growth, and tissue activities over a longer period. |
| **Components** | 1. **Sensory input**: Receptors (e.g., eyes, skin) detect the state of the body/surroundings. <br>2. **Integrative center**: The [[central nervous system]] (brain and spinal cord) stores information and generates thoughts. <br>3. **Motor output**: Transmits signals to execute actions. | Consists of [[Blood\|endocrine glands]] that secrete [[Functional Organization Of The Human Body And Control Of Internal Environment\|hormones]] directly into the bloodstream. |
| **Subsystems** | The [[autonomic nervous system]] operates subconsciously to control internal organs (e.g., heart rate, GI tract). | Includes hormones like [[insulin]], [[Thyroid Hormones\|thyroid hormone]], and [[parathyroid hormone]]. |
| **Speed of Action** | Milliseconds to seconds. | Minutes to days or even months. |

---

### Control Systems of the Body
To maintain homeostasis, the body utilizes several types of control systems, which predominantly operate on the principles of feedback.

#### 1. [[Feedback Regulation#Negative Feedback Mechanism|Negative Feedback Mechanism]]
This is the most common physiological control mechanism. It promotes stability by resisting changes in the internal environment.
*   **Mechanism**: If a physiological factor becomes excessive or deficient, a control system initiates a sequence of events that reverses the direction of the change, returning the factor toward a normal mean value.
*   **Examples**:
    *   **[[Baroreceptor Reflex]]**: When blood pressure rises, baroreceptors stretch and send signals to the brainstem to decrease heart rate and dilate blood vessels, thus lowering the pressure back to normal.
    *   **Carbon Dioxide Regulation**: An increase in tissue CO2 stimulates respiratory centers to increase ventilation, expiring more CO2 and lowering its concentration in the extracellular fluid.

#### 2. [[Feedback Regulation#Positive Feedback Mechanism|Positive Feedback Mechanism]]
Unlike negative feedback, this mechanism amplifies the initiating stimulus, moving the factor further away from its baseline. 
*   **Pathological Consequence**: Positive feedback is often described as a "vicious cycle" that can lead to instability and death. For example, if a person rapidly loses 2 liters of blood, the heart doesn't receive enough blood to pump effectively, arterial pressure falls, and coronary blood flow diminishes. This weakens the heart further, leading to progressively lower cardiac output and eventual death.
*   **Physiological Utility**: In a few specific scenarios, positive feedback is extremely useful and life-saving.

> **Mnemonic for Useful Positive Feedback:**
> **CAP** 
> *   **C** - **Clotting cascade** (Activation of one clotting factor activates dozens more)
> *   **A** - **[[Action potential]]** (Opening of voltage-gated Na+ channels triggers more channels to open)
> *   **P** - **[[Parturition]]** (Uterine contractions push the baby's head against the cervix, triggering oxytocin release, which causes stronger contractions)

#### 3. Feed-Forward Control (Adaptive Control)
Some body movements occur so rapidly that there is no time for nerve signals to travel from the periphery to the brain and back to correct a movement mid-action.
*   **Mechanism**: The brain anticipates the necessary movement and sends out feed-forward signals. If the executed movement is slightly incorrect, the brain receives sensory feedback *after the fact* and updates the neural pathways.
*   **Adaptive Control**: The next time the movement is required, the brain corrects the feed-forward signals. This is essentially a form of delayed negative feedback.

> [!warning] Diagram Alert
> flowchart demonstrating a negative feedback loop returning a variable to normal vs a positive feedback loop amplifying a stimulus, and a feed-forward anticipatory motor pathway

---

### Organ System Contributions to the Internal Environment
Various organ systems work in harmony to regulate specific parameters within the extracellular fluid:
*   **[[Examination of the Newborn#Respiratory System|Respiratory System]]**: Regulates the uptake of O2 and the elimination of CO2 to maintain pH and gas partial pressures.
*   **Gastrointestinal System**: Digests and absorbs essential nutrients (carbohydrates, fatty acids, amino acids) into the extracellular fluid.
*   **Liver and Metabolic Organs**: The liver performs critical detoxification, removing ingested drugs, chemicals, and metabolic waste products, secreting them into [[bile]] for elimination. It also alters the chemical compositions of many substances to more usable forms.
*   **Renal System (Kidneys)**: Controls the volume and electrolyte composition of body fluids. It filters plasma, reabsorbs necessary glucose and amino acids, and excretes wastes like urea and metabolic byproducts in the urine.
*   **[[Omega-3 Fatty Acid#Cardiovascular System|Cardiovascular System]]**: Acts as the primary transport mechanism, continually circulating blood and allowing fluids and nutrients to mix between the blood plasma and tissue interstitial fluids via the capillaries.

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
