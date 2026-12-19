---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 405
---

# Angina Pectoris

**Angina pectoris** is a clinical symptom complex of **ischaemic heart disease** characterized by paroxysmal and recurrent attacks of substernal or precordial chest discomfort. It is caused by transient **myocardial ischaemia** that falls short of inducing **myocardial necrosis** (which would define an infarction).

#### Clinical Presentation
*   **Nature of Pain:** Typically described as crushing, squeezing, constricting, choking, tightness, or heaviness in the chest. 
*   **Location & Radiation:** Located in the center or left side of the chest. It classically radiates to the left arm, shoulder, neck, and jaw.
*   **Duration:** Transient, usually lasting from 15 seconds to 15 minutes. 

> [!warning] Diagram Alert
> illustration showing the typical locations and radiation patterns of chest pain in angina pectoris

---

### Pathophysiology
The fundamental mechanism of **angina pectoris** is an imbalance between coronary blood supply and myocardial oxygen demand. This mismatch leads to **[[hypoxia]]**, decreased nutrient availability, and inadequate removal of metabolic wastes from the **myocardium**. 

Unlike a **[[Myocardial Infarction)|myocardial infarction]]**, the ischemia in angina is strictly transient and reversible, meaning there is no permanent cellular damage or death.

---

### Classification of Angina Pectoris

There are three overlapping clinical patterns of angina, each with distinct pathogenetic mechanisms and clinical features:

#### 1. Stable Angina (Typical Angina)
*   **Epidemiology:** The most common form of angina.
*   **Pathogenesis:** Caused by chronic stenosing **coronary atherosclerosis**. A fixed atherosclerotic plaque obstructs greater than 70% of the vascular cross-sectional area (termed **critical stenosis**). Because of this fixed narrowing, the vessels cannot dilate enough to meet increased myocardial oxygen demands.
*   **Triggers:** Predictably induced by physical exertion, emotional excitement, psychological stress, or heavy meals. It does *not* occur at rest.
*   **Relief:** Pain is promptly relieved by rest (which decreases myocardial demand) or the administration of **vasodilators** such as **nitroglycerin** or **[[calcium channel blockers]]** (which increase perfusion).
*   **ECG Findings:** Displays **ST segment depression** during attacks due to poor perfusion of the subendocardial region.

#### 2. Prinzmetal Angina (Variant Angina)
*   **Pathogenesis:** Caused by intense, intermittent **coronary vasospasm**. This spasm can occur in entirely normal vessels or adjacent to an **atherosclerotic plaque**. The exact trigger involves circulating adrenergics, local release of platelet contents, or impaired secretion of endothelial relaxing factors (e.g., **[[nitric oxide]]**).
*   **Triggers:** Unrelated to physical activity, heart rate, or blood pressure. It characteristically occurs *at rest*, often awakening the patient from sleep.
*   **Relief:** Responds rapidly to **vasodilators** (e.g., **nitroglycerin** and **calcium channel blockers**).
*   **ECG Findings:** Displays transient **ST segment elevation**, indicative of reversible transmural ischemia.

#### 3. Unstable Angina (Crescendo Angina / Preinfarction Angina)
*   **Pathogenesis:** Falls under the umbrella of **acute coronary syndrome**. It is triggered by an acute plaque change—specifically a small fissure, erosion, or rupture of an **atheromatous plaque**. This leads to **[[Platelets|platelet aggregation]]**, localized vasoconstriction, and the formation of a mural (non-occlusive) **thrombus**.
*   **Clinical Features:** Characterized by pain that occurs at rest or with minimal exertion. There is a recent increase in the frequency, duration, and severity of anginal episodes. 
*   **Relief:** The pain is *not* completely relieved by rest or **nitroglycerin**.
*   **Prognosis:** Highly dangerous; it is a clinical harbinger of an impending acute **myocardial infarction**.
*   **ECG Findings:** May show **ST segment depression** and/or **T wave inversion**, or the ECG may appear normal. 

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of the three different types of angina pectoris

---

### Summary Comparison of Angina Types

| Feature | Stable Angina | Prinzmetal (Variant) Angina | Unstable (Crescendo) Angina |
| :--- | :--- | :--- | :--- |
| **Pathogenesis** | Fixed **atherosclerotic plaque** (>70% stenosis) | **Coronary vasospasm** | Plaque rupture with non-occlusive **thrombus** |
| **Clinical Presentation** | Exertional chest pain | Chest pain at rest | Rest pain, increasing severity/frequency |
| **Relief** | Rest or **nitroglycerin** | **Vasodilators** | Incompletely relieved by rest/meds |
| **ECG Changes** | **ST segment depression** | **ST segment elevation** | **ST segment depression** or **T wave inversion** |
| **Cardiac Biomarkers** | Normal | Normal | Normal (distinguishes it from MI) |
| **Ischemia Type** | Subendocardial | Transmural | Subendocardial |

---

### Diagnostic Considerations
*   **Electrocardiogram** (ECG) is the most critical initial non-invasive test. A normal resting ECG does not rule out the disease, as changes may only appear during an acute attack.
*   **Cardiac biomarkers** (such as **cardiac troponin** and **[[creatine kinase]]**-MB) are strictly **NOT** elevated in any form of **angina pectoris**. If biochemical markers of **myocardial injury** are raised, the diagnosis shifts from angina to **myocardial infarction**.

> **Mnemonic for Triggers of Stable Angina:**
> Remember the **4 E's** that increase myocardial demand:
> *   **E**xertion (Physical activity)
> *   **E**motion (Stress)
> *   **E**ating (Heavy meals)
> *   **E**nvironment (Extreme cold)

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
