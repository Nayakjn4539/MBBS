---
status: pending
tags: []
subject: Physiology
topic: Organization Of Nervous System
up: 1104
---

# Subcortical Level of Function

### Subcortical Level of Function (Lower Brain Level)

The subcortical level of the [[central nervous system]] orchestrates the vast majority of the subconscious and automatic activities of the human body. Situated between the spinal cord and the cerebral cortex, this level of integration ensures life-sustaining physiological functions, emotional expression, and complex motor coordination occur seamlessly without requiring deliberate conscious thought. 

#### Key Anatomical Components
The subcortical level consists of several distinct but highly interconnected neural structures:
*   **Brainstem**: Includes the medulla oblongata, pons, and mesencephalon (midbrain).
*   **Diencephalon**: Primarily the Adrenal Gland and [[thalamus]].
*   **[[Cerebellum]]**
*   **[[Basal ganglia]]**
*   **[[Limbic system]]**: Includes structures like the [[amygdala]] and [[hippocampus]].

> [!warning] Diagram Alert
> Sagittal cross-section of the human brain highlighting the major subcortical structures including the brainstem, diencephalon, cerebellum, and basal ganglia

---

#### Major Functional Divisions

**1. Autonomic and Vital Functions**
Subconscious control of essential life-sustaining functions is heavily concentrated in the brainstem (specifically the medulla and pons).
*   **Cardiovascular regulation**: The vasomotor center in the medulla controls arterial blood pressure and heart rate via sympathetic nerve fibers and parasympathetic nerve fibers.
*   **Respiratory control**: The [[medullary respiratory centers]] and [[pontine respiratory centers]] generate the basic rhythm of breathing and adjust ventilation in response to changes in blood gases and pH.

**2. Vegetative and Endocrine Control**
The hypothalamus acts as the master regulator of Functional Organization Of The Human Body And Control Of Internal Environment and the head ganglion of the [[autonomic nervous system]].
*   **[[Water balance]]**: Controls thirst and regulates the secretion of [[antidiuretic hormone]] (ADH) to determine renal water retention.
*   **Temperature regulation**: Hypothalamic thermoreceptors detect blood temperature and initiate heat loss (sweating, vasodilation) or heat gain (shivering, vasoconstriction) mechanisms.
*   **Endocrine regulation**: Synthesizes releasing hormones and inhibiting hormones that govern the secretions of the anterior pituitary gland, controlling widespread endocrine systems.
*   **Appetite and energy expenditure**: Regulates feeding behavior and satiety in response to metabolic signals like [[leptin]] and [[glucose]].

**3. Motor Coordination and Equilibrium**
While the cerebral cortex initiates voluntary movements, the subcortical structures execute the precise timing, smoothing, and subconscious adjustments.
*   **Basal ganglia**: Responsible for the cognitive planning of sequential and parallel motor patterns and the suppression of unwanted movements. Dysfunctions here lead to movement disorders like [[Parkinson's disease]] or [[Huntington's disease]].
*   **Cerebellum**: Receives a copy of the motor plan and compares it with actual proprioceptive feedback to smooth out and coordinate complex movements.
*   **Equilibrium and Posture**: Maintained by the integration of signals in the older portions of the cerebellum, vestibular nuclei, and the reticular formation of the brainstem, controlling the axial and antigravity muscles.

**4. Behavioral, Emotional, and Reward Systems**
Emotional patterns and deep-seated behavioral drives can occur largely independently of the cerebral cortex.
*   **Limbic system**: Modulates emotions such as anger, fear, excitement, sexual response, and reactions to pain and pleasure. 
*   **Reward center**: Structures like the nucleus accumbens and ventral tegmental area process motivation, reward, and addiction using [[Dopamine Precursor - Levodopa|dopamine]] as a primary [[Neurotransmitter Exocytosis\|neurotransmitter]].
*   **Feeding reflexes**: Reflexive actions like salivation, licking of the lips, chewing, and swallowing are coordinated by areas in the medulla, pons, amygdala, and hypothalamus.

**5. Arousal and Sleep-Wake Transitions**
*   **[[Reticular Activating System]] (RAS)**: Located in the reticular formation of the brainstem, this system sends continuous excitatory signals to the thalamus and cerebral cortex, maintaining wakefulness and directing [[attention]]. Inhibiting this system transitions the brain into sleep.

---

#### Summary of Subcortical Structures and Functions

| Brain Region | Primary Subcortical Functions |
| :--- | :--- |
| **Medulla Oblongata** | Respiratory rhythm, blood pressure control, swallowing reflex, [[vomiting reflex]] |
| **Pons** | Modification of respiration, relay center for the cerebellum |
| **Hypothalamus** | Temperature regulation, water balance, endocrine control, appetite, autonomic tone |
| **Thalamus** | Sensory relay station (except olfaction), cortical arousal via the Reticular Activating System |
| **Cerebellum** | Motor coordination, posture, equilibrium, motor learning |
| **Basal Ganglia** | Cognitive control of motor activity, initiation of movement, suppression of involuntary movements |
| **Limbic System** | Emotion, [[motivation]], memory consolidation, survival drives (fight or flight) |

---

#### Mnemonic for Subcortical Functions
To remember the broad functions managed at the subcortical level, use the mnemonic **B-R-E-A-T-H-E-S**:

*   **B** - **Balance** & Posture (Cerebellum, Vestibular nuclei)
*   **R** - **Respiration** (Medulla, Pons)
*   **E** - **Emotions** (Limbic system)
*   **A** - **Autonomic control** (Vasomotor center, Cardiovascular center)
*   **T** - **Temperature regulation** (Hypothalamus)
*   **H** - **Hormones** (Hypothalamic-pituitary axis)
*   **E** - **Eating reflexes** and appetite (Hypothalamus, Brainstem)
*   **S** - **Subconscious motor control** (Basal ganglia)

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
