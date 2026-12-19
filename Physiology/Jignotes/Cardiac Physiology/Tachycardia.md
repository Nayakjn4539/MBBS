---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 183
---

# Tachycardia

### Tachycardia: Overview and Hemodynamics

Tachycardia is clinically defined as a fast heart rate, typically exceeding 100 beats per minute (bpm) in an adult. While it can be a normal physiological response, it frequently serves as a crucial clinical sign of underlying systemic or cardiac pathology. 

During an episode of tachycardia, the length of the cardiac cycle decreases. This reduction occurs primarily at the expense of diastole (the filling phase), while the duration of systole remains relatively stable. 
*   **Critical Consequence:** Because ventricular filling is restricted by the shortened diastolic period, excessively high heart rates (e.g., >200 bpm) lead to a precipitous drop in stroke volume and [[cardiac output]].

### Classification and Etiology

Tachycardias are broadly categorized based on their site of origin and mechanism of initiation.

#### 1. Sinus Tachycardia
Originates from the sinoatrial node (SA node) due to increased sympathetic tone or decreased parasympathetic tone (vagal tone). The electrocardiogram (ECG) is completely normal in morphology, but the R-R intervals are shortened.

**Physiological Causes:**
*   Exercise and physical exertion 
*   Emotion, anxiety, grief, or fear (Fight-or-flight response)
*   Pregnancy

**Pathological Causes:**
*   [[Fever]] (Increased body temperature directly increases SA node firing)
*   [[Metabolic Acidosis|Dehydration]] and hypovolemia
*   Blood loss anemia / Hemorrhage
*   [[Thyrotoxicosis]] (Hyperthyroidism)
*   Congestive heart failure (Compensatory sympathetic reflex)
*   [[Shock]]
*   [[Vitamin B1\|Beriberi]] and [[Paget's Disease of Bone|Paget's disease]] (High-output states)
*   Arteriovenous fistula

> **Mnemonic for Pathological Causes of Sinus Tachycardia:**
> Remember the acronym **FAST HR**:
> **F**ever
> **A**nemia / Arteriovenous fistula
> **S**hock / Sympathetic stimulation
> **T**hyrotoxicosis
> **H**eart failure
> **R**espiratory distress (Hypoxia)

#### 2. Ectopic and Re-entrant Tachycardias (Arrhythmias)
These arise from abnormal pacemaker sites or continuous re-entry circuits within the myocardium.

*   **Paroxysmal Supraventricular Tachycardia (PSVT):** Originates in the atria or atrioventricular junction (AV junction). The impulse often circles a reentry loop. Because ventricular activation proceeds over the usual His-Purkinje pathways, the QRS complex usually appears normal. 
*   **Paroxysmal Ventricular Tachycardia (PVT):** Originates from an ectopic focus within the ventricles. This condition is extremely dangerous and indicates considerable ischemic damage. It frequently degenerates into lethal ventricular fibrillation.

> [!warning] Diagram Alert
> representation of normal sinus rhythm versus sinus tachycardia, supraventricular tachycardia, and ventricular tachycardia on ecg

### Electrocardiogram (ECG) Features

| Type of Tachycardia | Origin Site | P Wave Characteristics | QRS Complex | Clinical Severity |
| :--- | :--- | :--- | :--- | :--- |
| **[[Abnormal Sinus Rhythms#Sinus Tachycardia\|Sinus Tachycardia]]** | SA Node | Normal, precedes every QRS | Normal (Narrow) | Usually benign/compensatory |
| **Paroxysmal Supraventricular Tachycardia** | Atria or AV Node | Often hidden in preceding T wave | Normal (Narrow) | Moderate; limits ventricular filling |
| **Ventricular Tachycardia** | Ventricular ectopic focus | Absent or obscured by QRS | Bizarre, widened | High; precursor to ventricular fibrillation |

### Clinical Features & Complications
*   **Palpitations:** Sensation of rapid or forceful beating.
*   **[[Syncope]] or Lightheadedness:** Due to severely reduced cardiac output and inadequate cerebral blood flow when ventricular filling time is critically impaired.
*   **[[Angina pectoris]]:** Increased heart rate dramatically increases myocardial oxygen demand while simultaneously reducing diastolic perfusion time for the coronary arteries. This mismatch triggers myocardial ischemia.
*   **Ventricular Fibrillation:** PVT can trigger chaotic, uncoordinated twitching of the ventricular muscle fibers, ceasing effective pumping entirely.

### Principles of Management
The management of a rapid heart rate depends heavily on its origin and the patient's hemodynamic stability.
1.  **Treat the Underlying Cause:** For sinus tachycardia, resolving fever, treating [[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]], or restoring [[Blood Volume Measurement|blood volume]] is the primary goal.
2.  **Vagal Maneuvers:** Techniques like carotid sinus massage stimulate baroreceptors, increasing vagal tone to the AV node and potentially terminating PSVT.
3.  **Pharmacotherapy:** Medications such as beta-blockers, [[calcium channel blockers]], and specific antiarrhythmic agents suppress abnormal pacemakers or slow AV nodal conduction.
4.  **Electrical Cardioversion:** In life-threatening emergencies (e.g., PVT with severe hypotension), a synchronized electrical shock is delivered to instantly reset the cardiac rhythm.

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
