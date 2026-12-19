---
status: pending
tags: []
subject: Physiology
topic: Cardiac Arrythmias And Electrocardiographic Interpretations
up: 269
Date: 2026-09-18
Time: 19:12
video link:
---

# Abnormal Sinus Rhythms

In a healthy individual, the normal heartbeat originates in the sinoatrial node (often called the SA node), which serves as the natural pacemaker of the heart. This is referred to as a normal sinus rhythm (NSR), which maintains a resting heart rate of approximately 70 beats/min. Variations in the discharge rate of the SA node are primarily regulated by the [[autonomic nervous system]]; specifically, sympathetic nervous activity increases the heart rate, while parasympathetic activity (or vagal tone) decreases it. Disturbances in this pacing lead to abnormal sinus rhythms, predominantly [[Abnormal Sinus Rhythms#Sinus Tachycardia|sinus tachycardia]] and [[Abnormal Sinus Rhythms#Sinus Bradycardia|sinus bradycardia]]. 

---

### Sinus Tachycardia

**Definition:** 
Sinus tachycardia is defined as an abnormally fast heart rate, specifically exceeding 100 beats/min in an adult. 

**Electrocardiogram (ECG) Findings:**
*   The wave morphology remains completely normal (normal [[P wave]], QRS complex, and [[T wave]]).
*   The duration of the cardiac cycle is significantly shortened, primarily observed as a decreased PP interval (and consequently, shortened RR interval) on the ECG.

> [!warning] Diagram Alert
> ECG tracing showing normal P-QRS-T complexes with shortened PP intervals representing sinus tachycardia

**Etiology (Causes):**
Changes in the cardiac frequency are characteristically gradual and can be triggered by normal physiological demands or underlying pathologies.
*   **Physiological Causes:** 
    *   Emotion, excitement, and [[Glycogenesis|exercise]] (due to direct sympathetic stimulation of the heart).
*   **Pathological Causes:**
    *   [[Fever]] (increased body temperature).
    *   [[Metabolic Acidosis|Dehydration]] and blood loss anemia (triggering compensatory sympathetic reflexes).
    *   [[Thyrotoxicosis]] (hyperthyroidism).
    *   [[Heart failure]] and various toxic conditions of the [[heart]].
    *   [[Vitamin B1\|Beriberi]], [[Paget's Disease of Bone|Paget's disease]], and the presence of an arteriovenous fistula.

> **Mnemonic for Sinus Tachycardia Causes: "FAST HR"**
> **F**ever
> **A**nemia
> **S**ympathetic stimulation (exercise, emotion)
> **T**hyrotoxicosis
> **H**eart failure / **H**ypovolemia (dehydration/blood loss)
> **R**educed vascular resistance (A-V fistula, Paget's)

---

### Sinus Bradycardia

**Definition:**
Sinus bradycardia is defined as a slow heart rate, specifically dropping below 60 beats/min. This occurs due to the suppression of the SA node.

**Electrocardiogram (ECG) Findings:**
*   Similar to tachycardia, the P wave, QRS complex, and T wave deflections are completely normal.
*   The cardiac cycle is prolonged, which is manifested as an extended PP interval on the tracing.

> [!warning] Diagram Alert
> ECG tracing showing normal P-QRS-T complexes with prolonged PP intervals representing sinus bradycardia

**Etiology (Causes):**
*   **Physiological Causes:**
    *   Commonly seen in well-trained athletes. Athletes have a very large stroke volume, so the prolonged ventricular filling time allows the heart to pump adequate blood even at a low rate.
    *   Intense fear or grief.
    *   Very old age and states of deep meditation (e.g., in yogis).
*   **Pathological Causes:**
    *   [[Sick sinus syndrome]] (dysfunction of the natural pacemaker).
    *   Raised intracranial pressure (e.g., secondary to brain tumors).
    *   [[Post-Hepatic Jaundice|Obstructive jaundice]].
    *   [[Myxedema]] (severe hypothyroidism).
    *   Drugs, notably beta blockers and [[digitalis]].

---

### Sinus Arrhythmia

While discussing abnormalities of the SA node, it is vital to note that a rhythmic variation in the heart rate tied to respiration is a normal, physiological occurrence. 

**Mechanism & Features:**
*   The heart rate accelerates during inspiration and decelerates during expiration. 
*   During inspiration, impulses from stretch receptors in the [[Anantomical development of lungs|lungs]] inhibit the cardioinhibitory area in the medulla oblongata.
*   This decreases the tonic vagal discharge (which normally keeps the heart rate slow), causing the heart rate to rise transiently. 
*   On an ECG or cardiotachometer, this is seen as variable spacing of the PP interval that synchronizes cyclically with the respiratory cycle.

---

### Summary Comparison Table

| Feature                     | Sinus Tachycardia                                                                         | Sinus Bradycardia                                        |
| :-------------------------- | :---------------------------------------------------------------------------------------- | :------------------------------------------------------- |
| **Heart Rate**              | > 100 beats/min                                                                           | < 60 beats/min                                           |
| **ECG Morphology**          | Normal P, QRS, T                                                                          | Normal P, QRS, T                                         |
| **PP interval**             | Shortened                                                                                 | Prolonged                                                |
| **Primary Autonomic Drive** | Sympathetic nervous system                                                                | Parasympathetic system (Vagal tone)                      |
| **Key Pathologies**         | [[Definition and Classification of Anemia\|Anemia]], Fever, Thyrotoxicosis, Heart failure | Sick sinus syndrome, Raised ICP, Myxedema, Beta blockers |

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
