---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 410
---

# Cardiac Arrhythmias

Cardiac arrhythmias are abnormalities in myocardial conduction that can manifest as sustained or sporadic (paroxysmal) events. These aberrant rhythms can be initiated anywhere within the conduction system, from the SA node down to the level of an individual myocyte. Depending on their anatomical origin, they are typically classified as either supraventricular arrhythmias (originating from the atrium) or [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]] (originating within the ventricular myocardium).

#### Clinical Manifestations
The clinical presentation of cardiac arrhythmias ranges from completely asymptomatic to fatal events. Common manifestations include:
*   **Heart Rate Abnormalities**: 
    *   **[[Tachycardia]]**: Fast heart rate.
    *   **[[Bradycardia]]**: Slow heart rate.
*   **Rhythm Abnormalities**: Irregular rhythm with normal ventricular contraction.
*   **Severe Disruptions**: 
    *   **Ventricular fibrillation**: Chaotic depolarization of the myocardium without functional ventricular contraction.
    *   **Asystole**: Complete absence of electrical activity.
*   **Patient Symptoms**: Patients may report a "racing heart" or palpitations (feeling of an irregular rhythm). Loss of adequate [[cardiac output]] due to sustained arrhythmias can produce lightheadedness (near [[syncope]]), loss of consciousness (syncope), or [[sudden cardiac death]].

#### Pathogenesis of Arrhythmias
Coordinated cardiac contraction depends heavily on the orderly transmission of electrical currents from myocyte to myocyte via specialized intercellular connections called [[gap junctions]]. Arrhythmias typically arise due to disruptions in this electrical synchronization:
1.  **Gap Junction Abnormalities**: Alterations in the structure or spatial distribution of gap junctions can cause arrhythmias. This is commonly seen in disorders such as [[ischemic heart disease]] and [[dilated cardiomyopathy]].
2.  **Myocardial Irritability**: Conditions such as [[Acute Limb ischemia|ischemia]], myocyte hypertrophy, and inflammation (e.g., [[myocarditis]] or [[sarcoidosis]]) promote increased electrical "irritability". This leads to spontaneous, aberrant myocyte depolarization.
3.  **Reentry Circuits**: Because myocytes are electrically interconnected, random depolarizations can cause inappropriate firing of adjacent cells. This creates abnormal, self-sustaining electrical pathways known as reentry circuits, which can lead to ventricular tachycardia and subsequently progress to fatal ventricular fibrillation.
4.  **Structural Disruptions**: The deposition of nonconducting materials (such as amyloid) and even small areas of [[fibrosis]] can physically block or disrupt normal myocyte-to-myocyte electrical signaling.

> [!warning] Diagram Alert
> illustration of a reentry circuit in the ventricular myocardium showing normal electrical flow versus a blocked pathway leading to a continuous circular activation loop

#### Heart Block (AV Node Dysfunction)
When the AV node becomes dysfunctional, varying degrees of heart block occur. These are classified by their severity:
*   **First-degree heart block**: Simple prolongation of the P-R interval observed on an electrocardiogram.
*   **Second-degree heart block**: Intermittent transmission of the electrical signal from the atria to the ventricles.
*   **Third-degree heart block**: Complete failure of signal transmission (complete heart block).

---

#### Inherited Arrhythmogenic Diseases (Channelopathies)
Several genetic mutations affecting cardiac ion channels (channelopathies) predispose individuals to life-threatening arrhythmias.

| Disorder | Causal Gene(s) | Channel / Function Affected | Key Clinical and ECG Features |
| :--- | :--- | :--- | :--- |
| **Long QT syndrome** | *KCNQ1*, *KCNH2* <br> *SCN5A*, *CAV3* | K+ channel (Loss-of-Function) <br> Na+ channel (Gain-of-Function) | Excessive prolongation of cardiac repolarization; patients often present with stress-induced syncope or sudden cardiac death; some forms are triggered by swimming. |
| **Short QT syndrome** | *KCNQ1*, *KCNH2* | K+ channel (Gain-of-Function) | Abbreviated repolarization intervals; presents with palpitations, syncope, and sudden cardiac death. |
| **Brugada syndrome** | *SCN5A*, *SCN1b* <br> *CACNB2b* | Na+ channel (Loss-of-Function) <br> Ca++ channel (Loss-of-Function) | ST segment elevations and right bundle branch block on ECG without structural heart disease; classically presents with syncope or sudden cardiac death during rest/sleep or after large meals. |
| **CPVT** *(Catecholaminergic polymorphic ventricular tachycardia)* | *RYR2* <br> *CASQ2* | Diastolic Ca++ release (Gain-of-Function) <br> Diastolic Ca++ release (Loss-of-Function) | No characteristic baseline ECG changes; presents in childhood with life-threatening arrhythmias due to adrenergic stimulation (stress-related). |

> [!warning] Diagram Alert
> schematic of the cardiac action potential highlighting the roles of Na+, Ca++, and K+ channels in relation to the QT interval

> **Mnemonic for the Pathogenesis of Arrhythmias:**
> Think of **"MAGIC"** to remember why arrhythmias occur:
> *   **M**yocardial ischemia (causes irritability)
> *   **A**bnormal gap junctions / Amyloid deposition
> *   **G**enetic channelopathies (e.g., Brugada syndrome)
> *   **I**nflammation (myocarditis)
> *   **C**ompensatory hypertrophy (leads to structural remodeling and fibrosis)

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
