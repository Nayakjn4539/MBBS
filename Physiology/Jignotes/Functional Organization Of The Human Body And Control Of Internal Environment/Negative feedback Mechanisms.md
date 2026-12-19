---
status: pending
tags: []
subject: Physiology
topic: Functional Organization Of The Human Body And Control Of Internal Environment
up: 10
---

# Negative feedback Mechanisms

### Negative Feedback Mechanisms in Homeostasis

A [[Feedback Regulation#Negative Feedback Mechanism|negative feedback mechanism]] is the primary method by which the human body maintains Functional Organization Of The Human Body And Control Of Internal Environment, ensuring the constancy of the internal environment (milieu intÃ©rieur). If a physiological factor becomes excessive or deficient, a control system initiates a series of changes that return the factor toward a certain mean value. The defining characteristic of a negative feedback loop is that the ultimate physiological response *opposes* or *negates* the initiating stimulus.

> [!warning] Diagram Alert
> Flowchart showing the basic components of a negative feedback loop where a stimulus activates a sensor, which sends a signal to a control center, triggering an effector to produce a response that negates the original stimulus

#### Components of a Negative Feedback Loop
Every negative feedback system requires distinct structural and functional components to operate effectively:
1. **Sensor (Receptor):** Specialized cellular structures that detect deviations in specific physiological variables (e.g., baroreceptors, [[chemoreceptors]], [[osmoreceptors]], [[thermoreceptors]]).
2. **Integrator (Control Center):** Typically located in the [[central nervous system]] (such as the Adrenal Gland or medulla oblongata) or an endocrine gland. It receives sensory input, compares it to the physiological set-point, and generates an output signal.
3. **Effector:** The organ, tissue, or cell (e.g., skeletal muscle, smooth muscle, secretory cells) that carries out the compensatory response to correct the deviation.

> **Mnemonic for Feedback Loop Components:**
> **SICE** your feedback!
> **S**ensor (detects the change)
> **I**ntegrator (receives the signal)
> **C**ompares to the normal set-point
> **E**ffector (executes the fix)

---

#### Classic Examples of Negative Feedback in the Human Body

##### 1. Regulation of Blood Pressure (The [[Baroreceptor Reflex]])
The rapid, moment-to-moment regulation of [[blood pressure]] relies heavily on neural negative feedback.
*   **Stimulus:** An acute increase in arterial blood pressure.
*   **Sensor:** Increased stretch is detected by high-pressure baroreceptors located in the carotid sinus and the aortic arch.
*   **Integrator:** Afferent signals are sent via the [[glossopharyngeal nerve]] and vagus nerve to the nucleus tractus solitarius in the medulla oblongata.
*   **Effector:** The cardioinhibitory center is stimulated, and the vasomotor center is inhibited. 
*   **Response:** There is an increase in parasympathetic tone (vagal discharge) and a decrease in sympathetic tone. This causes [[bradycardia]] (decreased heart rate) and vasodilation (decreased [[peripheral resistance]]), effectively lowering the blood pressure back to the normal range. 

##### 2. Regulation of Hormone Secretion (Hypothalamic-Pituitary Axes)
Most Functional Organization Of The Human Body And Control Of Internal Environment are tightly regulated by negative feedback to prevent overproduction and subsequent metabolic derangements.
*   **Stimulus:** High circulating levels of a peripheral hormone, such as [[Thyroid Hormones|thyroid hormone]] (T3 and T4) or [[cortisol]].
*   **Sensor/Integrator:** The cells of the anterior pituitary and the hypothalamus.
*   **Effector:** The suppression of tropic hormones. For example, high cortisol levels exert negative feedback on the hypothalamus to inhibit [[Corticotropin-Releasing Hormone]] (CRH) and on the anterior pituitary to inhibit [[Adrenocorticotropic Hormone]] (ACTH).
*   **Response:** Decreased stimulation of the [[adrenal cortex]] results in reduced cortisol synthesis and secretion, normalizing blood levels.

##### 3. Regulation of Body Fluid Osmolality
The maintenance of blood osmolality within a strict physiological range (275-299 mOsm/kg) is critical for cell survival and fluid balance.
*   **Stimulus:** An increase in blood osmolality (e.g., due to dehydration or excessive salt intake).
*   **Sensor:** Osmoreceptors in the anterior hypothalamus.
*   **Integrator:** The hypothalamus generates signals that travel down neuronal axons to the posterior pituitary.
*   **Effector:** Release of [[Antidiuretic Hormone|vasopressin]] (also known as Antidiuretic Hormone or ADH) into the systemic circulation. ADH acts on the renal collecting duct to trigger the insertion of [[aquaporins]].
*   **Response:** Increased water reabsorption from the urine back into the blood. This dilutes the [[extracellular fluid]], reducing osmolality back to normal and simultaneously shutting off further vasopressin release.

##### 4. Thermoregulation
Humans maintain a core body temperature near 37Â°C (98.6Â°F) despite wide variations in environmental temperatures.
*   **Stimulus:** An increase in core body temperature due to exercise or environmental heat.
*   **Sensor:** Thermoreceptors located in the skin and the anterior hypothalamus.
*   **Integrator:** The temperature-regulating centers in the hypothalamus.
*   **Effector:** Cutaneous [[blood vessels]] and sweat glands.
*   **Response:** The hypothalamus triggers [[cutaneous vasodilation]] (allowing heat to dissipate via radiation) and active [[Sweating Mechanism|sweating]] (allowing heat loss via evaporation). As the body temperature falls back to the set-point, these mechanisms are deactivated.

---

#### Summary of Negative Feedback Systems

| Regulated Variable | Sensor | Integrator | Effector | Compensatory Response |
| :--- | :--- | :--- | :--- | :--- |
| **Blood Pressure** | Baroreceptors (carotid/aortic) | Medulla oblongata | [[Heart]], Blood vessels | Bradycardia, Vasodilation |
| **Thyroid Hormone Levels** | Hypothalamus, Anterior Pituitary | Hypothalamus, Anterior Pituitary | [[Thyroid gland]] | Decreased [[Thyrotropin-Releasing Hormone\|TRH]] and [[Thyroid-Stimulating Hormone\|TSH]] secretion |
| **Blood Osmolality** | Osmoreceptors | Hypothalamus | Posterior Pituitary, Kidneys | Release of Vasopressin, increased Water reabsorption |
| **Body Temperature** | Thermoreceptors | Hypothalamus | Sweat glands, Cutaneous blood vessels | Sweating, Cutaneous vasodilation |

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
