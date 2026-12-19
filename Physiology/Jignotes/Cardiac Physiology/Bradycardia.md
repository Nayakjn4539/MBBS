---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 184
---

# Bradycardia

### Definition & Hemodynamic Impact
When the heart rate is less than 60 beats/min, the condition is defined as bradycardia (specifically [[Abnormal Sinus Rhythms#Sinus Bradycardia|sinus bradycardia]] if originating from the normal pacemaker). This typically occurs due to the suppression of the sinoatrial node (SA node). A very slow heart rate severely limits the capacity of the ventricles to fill during prolonged diastole, leading to a critically low [[cardiac output]] because the slow rate cannot be counterbalanced by a sufficiently large stroke volume. 

### Role of Autonomic Nervous System
Heart rate is primarily a parasympathetic function, and the basal heart rate is determined by the resting vagal tone. A decrease in heart rate directly reflects an increased vagal tone, which suppresses the firing of the sinoatrial node. Moderate parasympathetic stimulation via the vagus nerve decreases heart pumping by lowering the heart rate, while strong vagal stimulation can temporarily stop the heart entirely. 

### Etiology of Bradycardia
The causes of bradycardia can be broadly classified into physiological and pathological categories. 

| Category | Causes & Examples | Mechanisms & Notes |
| :--- | :--- | :--- |
| **Physiological** | **Athletes** | Well-trained athletes at rest have large stroke volume and very low heart rate. High vagal tone heavily suppresses the SA node. |
| | **Yogis** | Conscious/meditative control over autonomic responses. |
| | **Emotions** | Fear and grief can trigger severe parasympathetic activation. |
| | **Age** | Very old age. |
| **Pathological** | **Endocrine** | [[Myxedema]] [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]]) significantly depresses metabolic and cardiac activity. |
| | **Neurological** | Raised intracranial pressure (e.g., brain tumors) stimulates the cardioinhibitory center via Cushing's reflex. |
| | **Gastrointestinal** | [[Post-Hepatic Jaundice\|Obstructive jaundice]]. |
| | **Pharmacological** | Beta blockers, [[digitalis]], and other sympatholytic or vagomimetic agents. |
| | **Cardiac** | [[Sick sinus syndrome]], different types of heart block. |

*Mnemonic to remember pathological causes:* **H-BOMBD**
*   **H**eart blocks / **H**ypothyroidism (Myxedema)
*   **B**eta blockers
*   **O**bstructive jaundice
*   **M**asses in the brain (Raised intracranial pressure)
*   **B**radycardia-tachycardia syndrome (Sick sinus syndrome)
*   **D**igitalis 

> [!warning] Diagram Alert
> Electrocardiogram (ECG) tracing showing sinus bradycardia with a heart rate calculated at less than 60 beats per minute.

### Cardiovascular Reflexes Inducing Bradycardia
Several critical autonomic reflexes can dramatically slow the heart rate:
*   **Cushing's reflex:** Increased intracranial pressure (such as from brain tumors) causes reflex bradycardia by activating both the Cushing reflex and [[baroreceptor reflex]] pathways, overriding other signals to stimulate the medullary cardioinhibitory center.
*   **Baroreceptor reflex:** An increase in arterial blood pressure stretches baroreceptors in the carotid sinus and aortic arch, which reflexively stimulates the cardioinhibitory center (triggering increased vagal tone) and inhibits the vasomotor center, leading to bradycardia and vasodilation.
*   **Bezold-Jarisch reflex:** Activation of cardiopulmonary chemosensitive receptors by substances like [[serotonin]], capsaicin, or oxygen radicals during myocardial ischemia causes profound bradycardia, [[Postural Hypotension|hypotension]], and brief apnea.
*   **[[Adverse events following immnunization|Vasovagal syncope]] (Postural syncope):** Prolonged upright posture decreases intracardiac blood volume. Paradoxically, pressure receptors in the wall of the left ventricle respond by sending signals that trigger sudden marked bradycardia and decreased contractility, leading to a loss of consciousness due to insufficient cerebral blood flow.

### Conduction Defects Associated with Bradycardia
Pathologies in the cardiac conduction system frequently manifest as bradycardia:
*   **Sick sinus syndrome:** Also known as bradycardia-tachycardia syndrome or sinus node dysfunction. It is characterized by alternating periods of severe sinus bradycardia and [[tachycardia]] (or supraventricular tachycardia). The exceptionally slow natural pacemaker rhythm limits ventricular filling.
*   **[[Atrioventricular block]] (Heart Blocks):**
    *   *Second-degree AV block:* Some atrial impulses fail to conduct through the bundle of His, resulting in "dropped beats" of the ventricles, causing an overall slower ventricular rate. 
    *   *Complete heart block (Third-degree):* The atrial and ventricular rhythms are entirely independent. The ventricles are driven by a slow idioventricular rhythm (e.g., 40 beats/min or less). The volume of blood pumped is often inadequate, especially during exercise, leading to [[Stokes-Adams syndrome]] and [[syncope]].

### Clinical Manifestations & Management
*   **Clinical Presentation:** Patients with severe bradycardia often present with syncope (fainting), profound lightheadedness, and fatigue. This occurs primarily because the inadequate cardiac output fails to maintain sufficient cerebral blood flow. 
*   **Pharmacological Management:** Acute or procedure-induced bradycardia (e.g., during [[artificial respiration]] cessation) can be prevented or treated by blocking efferent vagal activity with **[[atropine]]** (a muscarinic receptor antagonist). 
*   **Electrical Management:** For conditions causing chronic, severe bradycardia, such as complete heart block, sick sinus syndrome, or a critically slow idioventricular rhythm, the implantation of an **artificial pacemaker** is frequently required to maintain an adequate heart rate and cardiac output.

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
