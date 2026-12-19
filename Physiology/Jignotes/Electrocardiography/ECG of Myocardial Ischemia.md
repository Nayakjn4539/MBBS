---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 264
---
# ECG of Myocardial Ischemia

### Clinical Presentation of Myocardial Ischemia on ECG

Myocardial ischemia occurs when the blood supply to the myocardium is insufficient to meet its metabolic demands, often leading to clinical symptoms like [[Angina Pectoris]]. The electrocardiogram (ECG) is a highly sensitive and critical tool used for diagnosing [[Acute Limb ischemia|ischemia]] and differentiating it from true Myocardial Infarction (tissue necrosis). 

> [!warning] Diagram Alert
> ECG tracing comparing a normal P-QRS-T complex with one showing ST segment depression and a symmetrically inverted T wave indicative of myocardial ischemia

#### 1. Primary ECG Hallmarks of Ischemia
The electrical abnormalities triggered by cellular [[hypoxia]] primarily affect ventricular repolarization, manifesting uniquely in the [[ST segment]] and the [[T wave]].

*   **ST Segment Depression**: The normal ST segment is isoelectric. The most common and classic ECG manifestation of myocardial ischemia is ST segment depression. This generally reflects *subendocardial ischemia*, as the subendocardium is the region most vulnerable to compromised coronary blood flow.
*   **T Wave Inversion**: Mild ischemia of the cardiac muscle alters the direction of ventricular repolarization. This is classically seen on the ECG as an inverted T wave.
*   **Reversibility**: In pure ischemia without infarction, these ECG changes are often dynamic and reversible. For example, a patient with Angina Pectoris may only show an abnormal [[current of injury]] on the ECG when the heart is actively overworked and experiencing moderate ischemia. 

#### 2. The Current of Injury (Pathophysiology)
Moderate to severe myocardial ischemia alters the cellular [[resting membrane potential]], leading to abnormal electrical currents flowing between healthy and ischemic tissue.
*   **Delayed Depolarization & Rapid Repolarization**: Ischemic cells depolarize later and repolarize much faster than normal cells. 
*   **Decreased Resting Membrane Potential**: Ischemic muscle cells lose their normal resting membrane potential during diastole. This creates a current of injury that flows into the infarct/ischemic zone during ventricular diastole.
*   **ECG Machine Effect**: The baseline shift caused by the current of injury presents as a depression in the TQ segment; however, standard ECG equipment records this baseline shift as an apparent ST segment abnormality.

---

### Differentiating Myocardial Ischemia from Myocardial Infarction

It is critical to differentiate transient ischemia from acute or old Myocardial Infarction (MI) using ECG findings. While ischemia usually presents with depression and inversions, infarction typically presents with elevations and permanent structural markers.

| ECG Feature | Myocardial Ischemia | Acute Myocardial Infarction | Old/Established Myocardial Infarction |
| :--- | :--- | :--- | :--- |
| **ST Segment** | **ST segment depression** | **ST elevation** in overlying leads | Returns to the isoelectric line |
| **T Wave** | **T wave inversion** | May initially peak, then invert as ST segment evolves | Deeply inverted and symmetric |
| **[[Q Wave]]** | Normal | Usually normal in the very early/hyperacute stage | **Pathological Q waves** appear (depth >25% of ensuing R wave) |
| **Reciprocal Changes** | Variable | Opposite leads show reciprocal ST segment depression | Variable |

*(Note: Severe, transmural ischemia can sometimes present with transient ST elevation, such as in Prinzmetal/vasospastic angina, but standard exertional ischemia strictly causes ST depression).*

---

### Localization of Ischemic/Infarcted Territories
The specific leads showing ST segment or T wave abnormalities help localize the exact region of the myocardium suffering from ischemia or infarction. 

*   **Anterior Ischemia/MI**: Leads I, aVL, and V3–V5
*   **Lateral Ischemia/MI**: Leads I, aVL, and V6
*   **Inferior Ischemia/MI** (Posterior): Leads II, III, and aVF
*   **Septal Ischemia/MI**: Leads V1–V3

> **💡 Mnemonic to Remember Ischemia vs. Infarction on ECG:**
> *   **ST D**epression = **S**ubendocardial **D**amage (**Ischemia**)
> *   **ST E**levation = **S**evere **E**picardial/Transmural Damage (**Acute Infarction**)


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
