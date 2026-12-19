---
status: pending
tags: []
subject: Anesthesia
topic: Resuscitation And Intensive Care
up: 216
---

# Glasgow Coma Scale

# Glasgow Coma Scale (GCS) in Resuscitation and Intensive Care

The Glasgow Coma Scale (GCS) is the most reliable and widely used clinical assessment tool for determining the baseline neurological function and the significance of a Traumatic Brain Injury (TBI) in a non-sedated, non-paralyzed patient. It is an essential component of the primary trauma survey, specifically under **"D" for Disability** in the ABCDE approach.

### 🧠 *Memory Trick for Maximum Scores: "4 Eyes, 5 Vowels, 6 Cylinder Motor"*
*   **Eyes:** Maximum of **4** points
*   **Verbal:** Maximum of **5** points (A-E-I-O-U)
*   **Motor:** Maximum of **6** points

---

### Component Breakdown and Scoring

The total GCS score is calculated by adding the *best* responses from the Eyes, Verbal, and Motor categories. The highest possible score is **15** (fully neurologically intact), and the lowest possible score is **3** (deep coma or brain death).

| Category | Score | Response & Clinical Explanation |
| --- | --- | --- |
| **Eyes (E)** <br> *(Maximum: 4)* | 4 <br> 3 <br> 2 <br> 1 | **Spontaneous**: Normal wakefulness, eyes open naturally.<br>**To speech / voice**: Opens eyes when spoken to or commanded.<br>**To pain**: Requires a painful stimulus (e.g., sternal rub, trapezius squeeze) to open eyes.<br>**Nil / Do not open**: No response whatsoever. |
| **Verbal (V)** <br> *(Maximum: 5)* | 5 <br> 4 <br> 3 <br> 2 <br> 1 | **Oriented**: Normal conversation; patient accurately knows their name, location, and the current time/date.<br>**Confused conversation**: Answers questions but is disoriented to time or place.<br>**Inappropriate words**: Random, disconnected speech; lacks normal conversational exchange.<br>**Incomprehensible sounds**: Moaning, groaning, or garbled sounds without recognizable words.<br>**Nil / No sounds**: Completely silent. |
| **Motor (M)** <br> *(Maximum: 6)* | 6 <br> 5 <br> 4 <br> 3 <br> 2 <br> 1 | **Obeys commands**: Follows simple instructions (e.g., "squeeze my fingers").<br>**Localizes to pain**: Purposeful movement toward the pain source in an attempt to remove it.<br>**Withdraws to pain**: Non-purposefully pulls the limb away from the painful stimulus.<br>**Abnormal flexion (Decorticate)**: Arms are flexed tightly inward over the chest with legs extended; indicates severe damage above the level of the brainstem.<br>**Abnormal extension (Decerebrate)**: Arms are extended and internally rotated; indicates severe, life-threatening brainstem damage.<br>**Nil / No response**: Flaccid paralysis. |

---

### Clinical Significance and Critical Thresholds

**1. The Intubation Threshold (GCS $\le$ 8)**
*   *Mnemonic: "Less than 8, Intubate!"* 
*   A GCS score of 8 or less signifies a severe head injury and a comatose state. 
*   At this level of consciousness, patients lose their protective airway reflexes (e.g., gag and cough reflexes) and can no longer maintain a patent airway. Endotracheal intubation is mandatory. 
*   Prognostically, a GCS $\le$ 8 on admission carries a high mortality rate of approximately 35%.

**2. The Importance of the Motor Score**
*   While the total score is useful, the **Motor (M)** score is the most predictive component of the GCS. 
*   A declining motor score on serial examinations is a massive clinical red flag. It strongly suggests progressing neurological deterioration, such as expanding intracranial hemorrhage or impending cerebral herniation, and prompts urgent neurosurgical evaluation and possible operative intervention.

---

### Confounding Factors and Limitations

When assessing the GCS in the emergency or intensive care setting, several external factors can skew the results:
*   **Iatrogenic Intoxication:** The prior administration of sedatives, opioids, or neuromuscular blocking agents can artificially depress the score. Illicit drugs and alcohol intoxication can also lead to clinical misclassification of the traumatic brain injury. 
*   **Untestable Components:** If a component physically cannot be tested, it must be documented rather than guessed. For instance, if a patient is already intubated or has severe maxillofacial trauma, the verbal score cannot be assessed. This is commonly documented with a "T" (e.g., V-tube or 1T).

---

### Application in Other Critical Care Scoring Systems

Because the GCS is a universal language for neurological status, it is heavily integrated into other morbidity and mortality scales:
*   **qSOFA (Quick Sepsis-related Organ Failure Assessment):** An altered mental status, strictly defined as a GCS < 15, is one of the three criteria used to rapidly identify patients at high risk of death from sepsis.
*   **Subarachnoid Hemorrhage (SAH) Grading:** The GCS score forms the backbone of the *World Federation of Neurological Surgeons (WFNS)* grading scale and is closely mapped to the *Hunt and Hess* scale to determine the severity and operative approach for ruptured cerebral aneurysms.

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
