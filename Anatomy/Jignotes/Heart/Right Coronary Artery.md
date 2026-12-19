---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 526
---

# Right Coronary Artery

The right coronary artery is one of the two main vessels providing oxygenated blood to the cardiac musculature, specifically dominating the supply to the right-sided chambers and the primary pacemakers of the heart.

#### Origin and Course
*   **Origin:** It arises from the anterior aortic sinus of the [[ascending aorta]].
*   **Initial Course:** The artery passes forwards between the pulmonary trunk and the right auricle. 
*   **Descent:** It descends vertically in the anterior part of the right atrioventricular (coronary) sulcus.
*   **Inferior Border:** It then winds around the inferior border (acute margin) of the heart to reach the diaphragmatic surface.
*   **Termination:** It passes backwards and to the left along the posterior part of the right coronary sulcus to reach the crux of the heart, where it terminates by anastomosing with the circumflex branch of the [[left coronary artery]].

> [!warning] Diagram Alert
> Course and branches of the right coronary artery on the sternocostal and diaphragmatic surfaces of the heart

#### Branches and Distribution
The right coronary artery gives off several key branches as it travels along the coronary sulcus to supply both the myocardium and the nodal tissues.

| Branch | Area of Distribution |
| :--- | :--- |
| **Right conus artery** | Infundibulum (outflow tract) of the right ventricle. |
| **Sinuatrial (SA) nodal artery** | Sinoatrial node; arises from the right coronary artery in 60-65% of cases. |
| **Right anterior ventricular rami** | Anterior surface of the right ventricle. |
| **Right marginal artery** | Arises at the acute margin, running along the inferior border towards the apex to supply adjoining areas. |
| **Posterior interventricular artery** | Descends in the posterior interventricular groove, supplying the diaphragmatic surfaces of both ventricles and the posterior 1/3 of the interventricular septum. |
| **Atrial branches** | Anterior, posterior, and lateral regions of the right atrium. |

#### Areas Supplied by the Right Coronary Artery
The vascular territory of the right coronary artery typically encompasses the following regions:
*   The entire right atrium.
*   The greater part of the right ventricle.
*   A small portion of the left ventricle adjoining the posterior interventricular groove.
*   The posterior one-third of the interventricular septum.
*   The conducting system of the heart, specifically the SA node (in 65% of cases), the AV node, and the AV bundle of His (except for a portion of the left bundle branch).

#### Clinical Anatomy
*   **Cardiac Dominance:** The dominance of the heart is determined by the origin of the posterior interventricular artery. In the majority of the population, this artery arises from the right coronary artery, resulting in **right cardiac dominance**.
*   **Functional End Arteries:** Although the coronary arteries have anatomical anastomoses, they act as functional end arteries. A sudden occlusion or thrombosis cannot be fully compensated by collateral circulation, frequently leading to myocardial infarction. 

**Mnemonic to remember the major branches of the Right Coronary Artery:**
**C**ats **S**ing **M**elodies **P**ast **A**ll-night
*   **C**onus artery
*   **S**A nodal artery
*   **M**arginal artery (Right)
*   **P**osterior interventricular artery (PDA)
*   **A**trial branches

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
