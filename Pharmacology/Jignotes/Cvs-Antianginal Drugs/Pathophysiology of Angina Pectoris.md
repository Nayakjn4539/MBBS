---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antianginal Drugs
up: 605
---

# Pathophysiology of Angina Pectoris

[[Angina pectoris]] is the primary symptomatic manifestation of ischaemic heart disease (also known as coronary artery disease). It is characterized by sudden, severe, and pressing substernal chest discomfort that often radiates to the left shoulder, the flexor aspect of the left arm, the jaw, the neck, or the epigastrium. 

The fundamental pathophysiological defect in angina pectoris is a critical imbalance between myocardial oxygen supply and myocardial oxygen demand. When the oxygen requirements of the cardiac tissue exceed the capacity of the coronary arteries to deliver oxygenated blood, myocardial ischemia occurs, provoking anginal pain.

### Determinants of the Oxygen Supply-Demand Balance

To understand the pathophysiology of angina, it is crucial to understand what drives the supply and demand of oxygen in the heart.

**1. Determinants of Myocardial Oxygen Demand**
The work performed by the heart determines how much oxygen it consumes. The primary factors include:
*   **Heart Rate:** A faster heart rate increases the number of contractions per minute, requiring more oxygen.
*   **Ventricular Contractility:** The intrinsic strength and vigor of the heart muscle's contraction.
*   **Ventricular Wall Tension:** The stress on the heart wall during systole, which is directly influenced by:
    *   *Preload* (ventricular end-diastolic volume/pressure).
    *   *Afterload* (systemic vascular resistance or aortic impedance).

*Mnemonic to remember the determinants of Myocardial Oxygen Demand:*
> **C-H-A-P**
> **C**ontractility
> **H**eart rate
> **A**fterload
> **P**reload

**2. Determinants of Myocardial Oxygen Supply**
*   **Coronary Blood Flow:** This is the predominant factor. Flow is proportional to the fourth power of the artery’s luminal radius. Any reduction in radius (e.g., via [[atherosclerosis]] or coronary vasospasm) severely compromises flow. Notably, blood flow to the highly vulnerable endocardium occurs almost exclusively during diastole.
*   **Oxygen-Carrying Capacity:** Influenced by systemic oxygenation and hemoglobin levels.

> [!warning] Diagram Alert
> A visual balance scale illustrating Myocardial Oxygen Supply (Coronary blood flow, O2 extraction) on one side, and Myocardial Oxygen Demand (Heart rate, Contractility, Preload, Afterload) on the other. A second part of the diagram should show cross-sections of a normal coronary artery, an artery with a stable atherosclerotic plaque, an artery with a ruptured plaque and thrombus, and an artery undergoing vasospasm.

### Classification and Pathophysiology of Angina Types

Based on the precise underlying mechanism of the supply-demand mismatch, angina pectoris is classified into three major types:

#### A. Stable Angina (Classical / Exertional Angina)
*   **Pathology:** The underlying cause is a fixed anatomical obstruction due to coronary atherosclerosis (atheromatous plaques narrowing the vessel lumen). 
*   **Mechanism:** At rest, the narrowed vessels can deliver adequate blood flow to meet the low baseline baseline demand. However, during conditions of increased myocardial oxygen demand (e.g., physical exertion, emotional stress), the rigid, narrowed arteries cannot dilate to increase coronary blood flow, leading to transient ischemia.
*   **Clinical Feature:** The pain is predictable and highly reproducible with exertion. It is promptly relieved by rest (which decreases demand) or the administration of sublingual nitroglycerin.

#### B. Variant Angina (Prinzmetal / Vasospastic Angina)
*   **Pathology:** Caused by localized and intense coronary artery spasm (frank contraction of the vascular smooth muscle). This spasm can occur in normal coronary arteries or be superimposed on existing atherosclerotic lesions.
*   **Mechanism:** The primary issue is an abrupt, unprovoked decrease in myocardial oxygen supply rather than an increase in demand. 
*   **Clinical Feature:** Attacks are entirely unpredictable and frequently occur at rest or during sleep (typically early morning). 

#### C. Unstable Angina (Acute Coronary Syndrome)
*   **Pathology:** Caused by the acute rupture or erosion of a vulnerable atheromatous plaque within the coronary artery.
*   **Mechanism:** Plaque rupture exposes thrombogenic subendothelial matrix, attracting immediate [[Platelets|platelet aggregation]] and the formation of a partial coronary thrombus. This leads to a sudden, critical reduction in coronary blood flow.
*   **Clinical Feature:** Anginal episodes become progressively worse, last longer, occur with minimal exertion, or happen at rest. This is a medical emergency as it represents incomplete vascular obstruction that frequently precedes total occlusion and subsequent [[Myocardial Infarction)|myocardial infarction]].

### Summary of Angina Subtypes

| Type of Angina | Primary Pathophysiological Defect | Primary Trigger | Response to Rest |
| :--- | :--- | :--- | :--- |
| **Stable Angina** | Fixed atherosclerotic plaque causing luminal narrowing | Increased O2 demand (Exercise, stress) | Rapidly relieved |
| **Variant Angina** | Coronary vasospasm temporarily occluding the vessel | Unprovoked; Spontaneous reduction in O2 supply | Unrelated to rest (occurs at rest) |
| **Unstable Angina** | Ruptured atheromatous plaque with partial thrombus formation | Abrupt, severe reduction in O2 supply | Not relieved; persists at rest |

### Cellular Consequences of Ischemia
Cardiac myocytes are strictly dependent on aerobic metabolism for survival and contractility. When oxygen supply drops below a critical threshold due to any of the mechanisms above, cellular bioenergetics fail. Anaerobic glycolysis ensues, leading to the accumulation of lactic acid, which stimulates localized pain receptors resulting in the sensation of angina. If the ischemic episode is transient, the cell injury is reversible. However, if the coronary occlusion persists (as in prolonged unstable angina), the affected myocytes undergo necrosis or apoptosis, marking the transition from angina to an irreversible myocardial infarction. The subendocardial region is the most vulnerable and is usually the first zone to experience ischemic injury.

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
