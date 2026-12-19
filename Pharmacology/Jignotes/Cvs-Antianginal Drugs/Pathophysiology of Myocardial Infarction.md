---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antianginal Drugs
up: 618
---

# Pathophysiology of Myocardial Infarction

### Overview of Myocardial Infarction
Myocardial Infarction (MI) is defined as the irreversible death or [[Tissue Necrosis|necrosis]] of the heart muscle. It is primarily caused by the complete occlusion of one or more coronary arteries by a thrombus, which completely stops [[Waldeyer's ring#Blood Supply|blood supply]] and tissue oxygenation to the affected portion of the myocardium. 

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of myocardial infarction, starting from atherosclerotic plaque rupture to coronary thrombosis, ischemia, and subsequent myocardial necrosis

### Pathophysiology and Mechanism of Injury

The development of Myocardial Infarction is a dynamic process characterized by a catastrophic imbalance in the myocardial oxygen supply and demand. The chronological sequence of pathophysiological events is as follows:

1. **Atherosclerotic Plaque Rupture**: The underlying pathology usually begins with atherosclerotic disease in the coronary arteries. An acute thrombus forms at the site of an atherosclerotic obstruction due to plaque rupture.
2. **Coronary Occlusion**: The newly formed thrombus causes an abrupt and complete or near-complete obstruction of the coronary blood flow.
3. **Hypoxia and Metabolic Shift**: Normal cardiac myocytes rely heavily on [[aerobic metabolism]] to function. When the oxygen supply drops below a critical threshold, the cells are forced into anaerobic metabolism. 
4. **Cellular Death**: Sustained myocardial ischemia results in irreversible cell injury, ultimately leading to the death of the cardiac myocytes via necrosis or [[apoptosis]]. In severely hypoperfused regions, apoptosis may initially act as an adaptive process to sacrifice jeopardized cells, thereby avoiding widespread membrane disturbance, before frank necrosis sets in.

### Classification of Myocardial Infarction (Acute Coronary Syndromes)

Based on the extent of the vascular obstruction and the thickness of the ventricular wall involved, Myocardial Infarction is classified within the spectrum of acute coronary syndromes:

*   **ST segment elevation myocardial infarction (STEMI)**: This occurs when the vascular obstruction is complete. It leads to full-thickness ventricular wall necrosis and a larger area of infarcted myocardium. It is characterized by prominent biochemical markers and marked ST segment elevation on the Electrocardiogram.
*   **Non-ST segment elevation myocardial infarction (NSTEMI)**: This represents an incomplete vascular obstruction. It is accompanied by partial-thickness necrosis and a relatively smaller area of myocardial necrosis. Biochemical markers are present in the blood, but the [[ST segment]] is not elevated.

### Clinical Presentation

The classic presentation of a Myocardial Infarction shares similarities with [[angina pectoris]] but is significantly more severe and of a much longer duration. 

**Key signs and symptoms include:**
*   Sudden, severe, crushing chest pain.
*   Diaphoresis (profuse sweating).
*   Nausea and vomiting.
*   [[Common Respiratory symptoms#Dyspnea|Dyspnea]] (shortness of breath).
*   A profound feeling of impending doom, often described by patients as a feeling "as if they are going to die".

### Diagnostic Markers

The diagnosis of Myocardial Infarction relies heavily on electrical and biochemical findings that reflect myocardial cell death and membrane dysfunction.

#### Electrocardiography (ECG) Changes
The leads that "look at" the infarcted region of the heart typically display specific electrical abnormalities.
*   ST elevation (in STEMI).
*   T wave inversion.
*   Pathological Q waves.

#### Biochemical Markers (Cardiac Enzymes)
When cardiac myocytes undergo necrosis, intracellular proteins and cardiac enzymes leak into the systemic circulation. 

| Enzyme/Biomarker | Significance in MI |
| :--- | :--- |
| **[[Cardiac troponins\|Troponin I]] and Troponin T** | Highly specific and sensitive biochemical markers of myocardial injury; their elevation clinically confirms cell death. |
| **[[Creatine kinase]] (CK-MB)** | A classic cardiac enzyme whose serum levels rise following heart muscle damage. |
| **[[Myoglobin]]** | An early, though less specific, marker released from damaged cardiac muscle cells. |
| **[[Lactate dehydrogenase]] (LDH)** | Elevates later in the course of an MI; indicates tissue breakdown. |

*Mnemonic to remember the cardiac biomarkers for MI:*
> **"To Catch My Love"**
> **T** = Troponin I/T
> **C** = Creatine kinase (CK-MB)
> **M** = Myoglobin
> **L** = Lactate dehydrogenase (LDH)

### Complications of Myocardial Infarction

The mechanical and electrical failure resulting from myocardial necrosis can lead to severe, often fatal, complications. 

*   **[[Cardiac arrhythmias]]**: Electrical instability and dysrhythmia frequently occur following the death of cardiac myocytes.
*   **[[Heart failure]]**: Mechanical failure of the ventricle due to the loss of contractile tissue.
*   **[[Cardiovascular Diseases|Hypertension]]**: Can occur as a compensatory or reactive mechanism.
*   **Emboli formation**: Stasis of blood or abnormal wall motion can lead to the formation and dislodgement of intracardiac thrombi.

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
