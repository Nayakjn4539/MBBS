---
status: pending
tags: []
subject: Physiology
topic: Cardiac Arrythmias And Electrocardiographic Interpretations
up: 281
---

# Atrial Flutter

### Definition and Pathophysiology
Atrial flutter is a specific type of cardiac arrhythmia characterized by rapid, abnormal electrical activity within the atria. 
* **Mechanism:** It is driven by a single, large re-entrant circuit—often referred to as a circus movement—that loops continuously around the atrial tissue. 
* Unlike the chaotic and completely disorganized pathways seen in [[atrial fibrillation]], the pathways of impulses in atrial flutter follow a highly organized and defined loop.

> [!warning] Diagram Alert
> visual representation of the circus movement and pathways of impulses in atrial flutter compared to atrial fibrillation

### Electrocardiographic (ECG) Features
Recognizing atrial flutter on an electrocardiogram requires identifying specific waveform morphologies and conduction ratios:
* **Atrial Rate:** The atria depolarize at an extremely fast rate, typically around 250 beats per minute.
* **Flutter Waves:** The rapid, continuous atrial depolarizations produce a classic saw tooth appearance on the ECG trace, effectively replacing normal P waves.
* **Ventricular Rhythm & AV Block:** The AV node has a physiological refractory period that protects the ventricles from matching the dangerously high atrial rate. Consequently, a functional [[atrioventricular block]] occurs.
* **Conduction Ratios:** The overall rhythm is often defined by the ratio of atrial impulses to ventricular contractions. For example, a 2:1 block occurs when the atrial rate is 250 beats/min, but the AV node only conducts every second impulse, limiting the ventricular rate to 125 beats/min.

| Feature | Presentation in Atrial Flutter |
| :--- | :--- |
| **Atrial Rate** | ~250 beats/min |
| **Ventricular Rate** | Typically ~125 beats/min (in a standard 2:1 conduction) |
| **Waveform Morphology** | Classic saw tooth appearance replacing normal P waves |
| **Rhythm Regularity** | Usually regular (due to fixed atrioventricular block ratios such as 2:1 or 3:1) |

### Clinical Significance and Complications
* **Survivability:** While conditions like ventricular fibrillation are rapidly fatal, atrial flutter and atrial fibrillation are not usually immediately life-threatening. Many patients can function relatively normally despite the electrical disturbance.
* **Hemodynamic Impact:** Because the atria fail to contract and relax rhythmically and effectively, blood flow within the atrial chambers becomes sluggish.
* **Risk of Thromboembolism:** The stagnation of blood greatly increases the tendency for blood clots (thrombi) to form within the atria. If these clots dislodge, they can travel as emboli to either the pulmonary or systemic vascular beds, leading to severe complications like stroke or pulmonary embolism.

### Management
* **Anticoagulation:** Because of the high risk of clot formation associated with the lack of rhythmic atrial contraction, patients are generally treated with anticoagulant drugs, such as dicumarol, to prevent thromboembolic events.

> **Mnemonic for ECG pattern:** 
> I **SAW** a **FLUTTER**ing bird. (Atrial **FLUTTER** is characterized by a **SAW** tooth appearance on the ECG).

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
