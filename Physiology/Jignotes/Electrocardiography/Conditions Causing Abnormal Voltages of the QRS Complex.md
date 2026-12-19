---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 261
---

# Conditions Causing Abnormal Voltages of the QRS Complex

The QRS complex represents the electrical depolarization of the ventricles. Abnormalities in the amplitude (voltage) of the QRS complex typically reflect changes in the underlying cardiac muscle mass, specific electrolyte imbalances, or conditions that alter the conduction of electrical signals to the body surface. 

#### High-Voltage QRS Complexes
A high-voltage QRS complex occurs when the electrical potentials recorded in the electrocardiographic leads are considerably greater than normal. In general, a patient is considered to have a high-voltage ECG when the sum of the voltages of all the QRS complexes in the three standard leads is greater than 4 millivolts.

*   **Ventricular Hypertrophy**: The most common cause of high-voltage QRS complexes is an increased muscle mass of the heart, which typically results from [[Remodeling of Muscle#Muscle Hypertrophy|muscle hypertrophy]] in response to an excessive workload on one part of the heart. The increased quantity of muscle generates increased electrical activity around the heart.
    *   *Left Ventricular Hypertrophy (LVH)*: The left ventricle hypertrophies when a person has high systemic arterial blood pressure ([[Systemic hypertension|hypertension]]). 
    *   *Right Ventricular Hypertrophy (RVH)*: The right ventricle hypertrophies when it must pump blood through a stenotic pulmonary valve or when the pulmonary arterial pressure is elevated.
*   **Electrolyte Imbalance**:
    *   *[[Hypernatremia]]*: Elevated plasma sodium can lead to the appearance of high-voltage ECG complexes, although other [[Hyperkalemia#ECG Changes|ECG changes]] are usually normal.

#### Low-Voltage QRS Complexes
Decreased voltage of the QRS complex can result from a loss of functional myocardium or specific electrolyte shifts. *(Note: Information regarding extra-cardiac causes of low voltage, such as emphysema and effusions, is not from the provided sources and should be independently verified.)*

*   **Decreased Muscle Mass**:
    *   *Old Myocardial Infarction*: A prior myocardial infarction leads to a local loss of functional [[cardiac muscle]] and the development of local points of cardiac signal conduction block. This replacement of functional tissue with electrically inert scar tissue causes decreased voltage, bizarre QRS patterns (such as prominent Q waves), and QRS prolongation.
*   **Electrolyte Imbalance**:
    *   *[[Hyponatremia]]*: Low plasma sodium levels can cause the appearance of low-voltage ECG complexes.
*   **Conditions Surrounding the Heart (Extracardiac Insulation)**: *(Independent verification recommended)*
    *   *[[Pericardial Effusion]]*: Fluid in the pericardial space short-circuits electrical currents, reducing the potential recorded at the body surface.
    *   *[[Pleural Effusion]]*: Fluid in the pleural space similarly acts as an electrical insulator around the heart.
    *   *[[Emphysema]]*: Excessive air trapped in the lungs insulates the heart, decreasing the transmission of cardiac electrical potentials to the chest wall.

> [!warning] Diagram Alert
> ECG tracings comparing a normal QRS complex, high-voltage QRS in ventricular hypertrophy, and low-voltage QRS in an old myocardial infarction or pericardial effusion

#### Summary of Abnormal Voltages

| Voltage Abnormality | Primary Mechanism | Clinical Conditions |
| :--- | :--- | :--- |
| **High-Voltage QRS** | Increased cardiac muscle mass or specific electrolyte shifts | Left Ventricular Hypertrophy, Right Ventricular Hypertrophy, Hypernatremia |
| **Low-Voltage QRS** | Loss of functional myocardium, electrical insulation, or electrolyte shifts | Old Myocardial Infarction, Hyponatremia, Pericardial Effusion\*, Pleural Effusion\*, Emphysema\* |

*\*Denotes information from outside the provided sources.*

**Mnemonic for Causes of Low Voltage QRS:**
Remember **HEMPP**:
*   **H** - Hyponatremia
*   **E** - Emphysema*
*   **M** - Myocardial Infarction (Old)
*   **P** - Pericardial Effusion*
*   **P** - Pleural Effusion*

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
