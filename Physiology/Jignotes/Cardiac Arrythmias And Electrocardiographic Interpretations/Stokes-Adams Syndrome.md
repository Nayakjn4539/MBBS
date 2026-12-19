---
status: pending
tags: []
subject: Physiology
topic: Cardiac Arrythmias And Electrocardiographic Interpretations
up: 273
---

# Stokes-Adams Syndrome

### Definition & Overview
Stokes-Adams syndrome (also known as Stokes-Adam syndrome) refers to periodic fainting spells (syncope) and dizziness caused by acute cerebral ischemia. This condition is a classic clinical manifestation of complete heart block (or third-degree heart block), where there is a sudden and complete interruption of the electrical impulses traveling from the atria to the ventricles. 

### Pathophysiology & Mechanisms
The sequence of events leading to a syncopal attack in Stokes-Adams syndrome is a direct consequence of mechanical and electrical dissociation in the heart:
*   **Conduction Interruption:** Electrical impulses from the SA node fail to reach the ventricles, often due to a block distal to the bundle of His.
*   **AV Dissociation:** The atria and ventricles begin to beat at completely different, independent rates.
*   **Severe Bradycardia:** The intrinsic ventricular rate drops drastically to as low as 15 to 20 beats per minute.
*   **Ventricular Standstill:** Occasionally, there is a prolonged interval of ventricular standstill at the exact onset of the complete block before a ventricular escape rhythm emerges, which can be highly detrimental or even fatal.
*   **Hemodynamic Collapse:** The extremely slow heart rate results in inefficient pumping and a severe drop in [[cardiac output]], particularly failing to meet demands during muscular exercise.
*   **Cerebral Ischemia:** The decreased cardiac output leads to insufficient cerebral blood flow, causing the patient to experience dizziness and sudden fainting attacks.

> [!warning] Diagram Alert
> A flowchart illustrating the pathophysiological cascade from third-degree AV block to decreased cardiac output, cerebral ischemia, and ultimately the syncopal attacks characteristic of Stokes-Adams syndrome

### Electrocardiographic (ECG) Interpretations
In a patient suffering from Stokes-Adams syndrome, the underlying ECG will typically display the hallmark features of third-degree heart block:
*   **P waves and QRS complexes** are entirely independent of one another (no consistent PR interval).
*   The atrial rate (P-P interval) is usually normal, while the ventricular rate (R-R interval) is profoundly slow and regular.

### Clinical Features & Diagnosis
Stokes-Adams syndrome is classified as a primary form of cardiogenic syncope. 
*   **Sudden Syncope:** Patients experience pronounced lightheadedness and fainting without prior warning. 
*   **Absence of Pulse:** During the attack, the pulse may be completely absent or profoundly slow.
*   **Differential Diagnosis:** Must be differentiated from other causes of cardiogenic syncope (such as [[aortic stenosis]], [[Myocardial Infarction)|myocardial infarction]], or sinus arrest) and non-cardiogenic syncope (such as vasovagal syncope, postural syncope, or metabolic syncope).

| Feature | Description |
| :--- | :--- |
| **Primary Trigger** | complete heart block / third-degree AV block |
| **Ventricular Rate** | 15 - 20 beats/min |
| **Cerebral Effect** | Cerebral ischemia due to insufficient blood flow |
| **Key Symptoms** | Dizziness, fainting spells / syncope |

### Treatment & Management
Because the profound bradycardia and resulting loss of cerebral blood flow can be life-threatening, urgent intervention is required:
*   **Artificial Pacemaker:** The definitive and most effective treatment for Stokes-Adams syndrome and complete heart block is the implantation of an artificial pacemaker. 
*   **Mechanism of Treatment:** The pacemaker acts as a battery-operated electrical stimulator that provides continued rhythmical impulses to the ventricles, ensuring an adequate cardiac output is maintained and preventing further syncopal episodes.

***

**Mnemonic to Remember Stokes-Adams Syndrome:**
Think of the word **S.T.O.K.E.S.**
*   **S**yncope (sudden fainting spells)
*   **T**hird-degree heart block
*   **O**utput (cardiac) drops severely
*   **K**nocked out (due to cerebral ischemia)
*   **E**CG shows complete AV dissociation
*   **S**tandstill (prolonged ventricular standstill can occur)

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
