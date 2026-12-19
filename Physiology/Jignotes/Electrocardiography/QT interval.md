---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 247
---

### QT Interval

The QT interval is a critical electrocardiographic measurement that represents the total duration of both ventricular depolarization and ventricular repolarization. It signifies the entire period of electrical systole of the ventricles and is closely correlated with the mean action potential duration of the ventricular myocytes. 

> [!warning] Diagram Alert
> diagram of a normal ecg waveform highlighting the beginning of the q wave to the end of the t wave indicating the qt interval

#### Measurement and Normal Values
*   **Measurement Landmarks:** It is measured from the beginning of the [[Q wave]] (or the onset of the QRS complex) to the very end of the [[T wave]].
*   **Normal Duration:** The normal duration is approximately 0.40 to 0.43 seconds (400–430 milliseconds).
*   **Rate Dependence:** The duration of the QT interval varies inversely with the heart rate. Because the duration of the myocardial cell action potential shortens as the heart rate speeds up, the QT interval is shorter at faster heart rates and longer at slower heart rates. 

#### Clinical Significance and Abnormalities

Abnormalities in the QT interval are powerful indicators of underlying electrolyte disturbances, drug toxicity, or genetic channelopathies. 

**1. Prolonged QT Interval**
A prolongation of the QT interval indicates delayed ventricular repolarization, making the heart vulnerable to life-threatening [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]]. 
*   **Electrolyte Abnormalities:** 
    *   **[[Hypocalcemia]]:** Prolongs the QT interval primarily by lengthening the [[ST segment]].
    *   **[[Hypokalemia]]:** Causes a prolonged QT interval, prominent U waves, and ST depression.
*   **Pharmacologic Agents:** Antiarrhythmic drugs, notably **Pharmacology/Jignotes/Cvs-Antiarrythmic Drugs/Quinidine** and **Amiodarone**, are classic causes of a prolonged QT interval.
*   **Congenital Long QT Syndrome (LQTS):** A genetic condition caused by mutations in ion channels that prolong the [[ventricular action potential]]. Two prominent mutations include:
    *   **HERG gene:** A mutation on chromosome 7 affecting a K+ channel.
    *   **SCN5A gene:** A mutation on chromosome 3 affecting a Na+ channel.
*   **Clinical Consequences:** Patients with a prolonged QT interval are at high risk for developing early afterdepolarizations, which can trigger a specific form of polymorphic ventricular tachycardia known as **torsades de pointes**. This dangerous rhythm can be self-limited or rapidly progress into fatal **ventricular fibrillation** and **[[sudden cardiac death]]**. 

> [!warning] Diagram Alert
> ecg tracing showing the classic twisting of the points morphology of torsades de pointes evolving from a prolonged qt interval

**2. Shortened QT Interval**
*   **[[Hypercalcemia]]:** Abnormally high plasma calcium levels shorten the QT interval and are often associated with flattened T waves. 

#### Summary Table: Factors Altering the QT Interval

| Condition | Effect on QT Interval | Associated ECG Findings |
| :--- | :--- | :--- |
| **Hypocalcemia** | Prolonged | Lengthened ST segment |
| **Hypokalemia** | Prolonged | Prominent [[U wave]], ST depression, T wave inversion |
| **Hypercalcemia** | Shortened | Flattened T waves |
| **Quinidine / Amiodarone** | Prolonged | Risk of torsades de pointes |
| **Long QT Syndrome** | Prolonged | Congenital mutations (e.g., HERG gene, SCN5A gene) |

---

### Mnemonic
To easily recall the major pathological factors that **lengthen** the QT interval, remember: **"A Q-T is LOW"**
*   **A** = **Amiodarone** 
*   **Q** = **Quinidine** 
*   **T** = **Torsades de pointes** (The fatal complication you are trying to avoid)
*   **LOW** = **Low** electrolytes (**Hypocalcemia**, **Hypokalemia**)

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
