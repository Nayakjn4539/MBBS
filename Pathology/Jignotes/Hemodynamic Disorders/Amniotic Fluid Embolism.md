---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 88
---

# Amniotic Fluid Embolism

#### Definition and Epidemiology
*   An amniotic fluid embolism is an ominous and life-threatening complication of labor and the immediate postpartum period.
*   It occurs when [[amniotic fluid]] containing fetal cells and tissue debris enters the maternal circulation.
*   It ranks as the fifth most common cause of [[maternal mortality]] worldwide and accounts for roughly 10% of maternal deaths in the United States.
*   **Incidence:** It is a rare event, occurring in approximately 2 to 6 in 100,000 deliveries.
*   **Prognosis:** The condition carries a catastrophic mortality rate of up to 80%. Among the patients who survive the initial event, up to 85% suffer from a permanent neurologic deficit.

#### Etiopathogenesis
The pathophysiology of this condition is primarily driven by biochemical mediators rather than simple mechanical obstruction of the vessels. 

1.  **Portal of Entry:** The entry of amniotic fluid into the maternal bloodstream occurs through ruptured uterine veins, torn cervical veins, or a tear in the placental membranes.
2.  **Circulatory Pathway:** Once in the venous circulation, the amniotic fluid emboli travel to the right side of the heart and eventually lodge within the [[pulmonary circulation]].
3.  **Biochemical Activation (The Core Mechanism):**
    *   **Coagulation Cascade:** Amniotic fluid possesses high thromboplastin activity, which biochemically activates coagulation factors and initiates a potentially fatal disseminated intravascular coagulation (DIC).
    *   **Immune & Vasoactive Response:** Components of the [[Natural Killer Cells|innate immune system]] are activated by the foreign debris, leading to the massive systemic release of vasoactive substances.
4.  **Cardiopulmonary Collapse:** These vasoactive substances trigger severe acute pulmonary hypertension and consequent right heart failure. This rapidly progresses to systemic [[hypoxia]], secondary left heart failure, [[Hemodynamic Pulmonary Edema|pulmonary edema]], and diffuse alveolar damage.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of amniotic fluid embolism starting from uterine vein rupture to the development of DIC, pulmonary hypertension, right heart failure, and diffuse alveolar damage

#### Clinical Features
The onset is characteristically abrupt and devastating, presenting usually at the end of labor or in the immediate postpartum period.
*   Sudden, severe [[Common Respiratory symptoms#Dyspnea|dyspnea]] and [[Cyanosis in newborn|cyanosis]].
*   Profound hypotensive shock.
*   Neurologic impairment ranging from severe headache to [[seizures]] and [[coma]].
*   Rapid onset of a bleeding diathesis due to disseminated intravascular coagulation.

> **Mnemonic for Clinical Presentation:**
> **S**udden **C**ollapse **D**uring **N**ormal **D**elivery
> *   **S**hock
> *   **C**yanosis
> *   **D**yspnea
> *   **N**eurologic impairment (seizures/coma)
> *   **D**IC (Disseminated Intravascular Coagulation)

#### Pathologic and Morphologic Findings
*   **Pulmonary Microvasculature:** Shows mechanical obstruction by amniotic debris (such as fetal cells) combined with widespread microvascular thrombosis due to systemic disseminated intravascular coagulation.
*   **Lung Parenchyma:** Exhibits profound pulmonary edema and diffuse alveolar damage due to severe hypoxia and secondary left heart failure.

#### Differential Comparison

| Feature | Amniotic Fluid Embolism | Classical Pulmonary Thromboembolism |
| :--- | :--- | :--- |
| **Embolus Composition** | Amniotic fluid, fetal cells, and tissue debris | Dislodged blood clot (usually from [[deep vein thrombosis]]) |
| **Primary Mechanism of Injury** | Severe biochemical activation of the innate immune system and coagulation factors | Primarily mechanical obstruction of the pulmonary arterial tree |
| **Coagulation Status** | Invariably associated with rapidly fatal disseminated intravascular coagulation | Not typically associated with primary [[Disseminated Intravascular Coagulopathy\|DIC]] |
| **Timing** | End of labor or the immediate postpartum period | Prolonged immobilization, post-surgery, or hypercoagulable states |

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
