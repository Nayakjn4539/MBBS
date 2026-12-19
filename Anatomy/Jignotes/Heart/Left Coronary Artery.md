---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 527
---

# Left Coronary Artery

### Origin and Course
The Left Coronary Artery (LCA) is a major blood vessel responsible for supplying oxygenated blood to the heart musculature. 
*   **Origin:** It arises from the **left posterior aortic sinus** of the [[Ascending aorta]]. 
*   **Caliber:** It is generally larger in caliber than the right coronary artery and supplies a greater volume of the myocardium.
*   **Course:** After its origin, the LCA passes between the pulmonary trunk and the left auricle. Almost immediately, it divides into two major terminal branches: the anterior interventricular artery and the circumflex artery.

> [!warning] Diagram Alert
> anterior and posterior views of the heart demonstrating the course and distribution of the left coronary artery and its branches

### Major Branches
#### 1. Anterior Interventricular Artery 
Also widely known in clinical practice as the **Left Anterior Descending (LAD)** artery.
*   **Course:** Passes downwards through the anterior interventricular sulcus. It winds around the inferior border (apex) of the heart to reach the diaphragmatic surface, where it anastomoses with the posterior interventricular artery.
*   **Key Branches:**
    *   **Diagonal artery:** Supplies the anterior surface (sternocostal surface) of the left ventricle.
    *   **Septal branches:** Supply the anterior two-thirds of the Interventricular septum.
    *   **Left conus artery:** Forms an arterial ring (annulus of Vieussens) around the pulmonary trunk by anastomosing with a corresponding branch from the right coronary artery.

#### 2. Circumflex Artery
*   **Course:** Runs in the left anterior Coronary sulcus (atrioventricular groove), curves around the left border of the heart, and continues into the left posterior coronary sulcus. It terminates by anastomosing with the right coronary artery near the crux of the heart.
*   **Key Branches:**
    *   **Left marginal artery (Obtuse marginal):** Arises at the left border of the heart and descends toward the apex, supplying the left ventricle.
    *   **Atrial and ventricular branches:** Supply the left atrium and the posterior wall of the left ventricle.
    *   **SA nodal artery:** Originates from the circumflex artery in approximately 35% to 40% of individuals to supply the Sinoatrial (SA) node.

### Area of Distribution
The structures supplied by the left coronary artery are summarized below:

| Cardiac Region/Structure | Specific Areas Supplied |
| :--- | :--- |
| **Chambers** | Left atrium, most of the left ventricle, and a small adjoining part of the anterior right ventricle. |
| **Cardiac Septum** | Anterior two-thirds of the interventricular septum. |
| **Conducting System** | Left bundle branch of the AV bundle; SA node (in 35-40% of cases). |

### Clinical Anatomy
*   **Functional End Arteries:** Although the branches of the coronary arteries anastomose with each other, they are "functional end arteries." If one artery is suddenly blocked, the anastomoses are insufficient to compensate and maintain adequate blood flow to the myocardium.
*   **Ischemic Heart Disease:** Incomplete obstruction, usually due to atherosclerosis or spasm of the coronary artery, leads to **angina pectoris**. This presents as agonizing pain in the precordial region that commonly radiates down the medial side of the left arm.
*   **Myocardial infarction:** Complete occlusion of a major branch (most often the LAD) results in localized tissue necrosis. The overall prognosis for a major left coronary artery blockage is generally poor due to the large volume of myocardium it supplies.
*   **Cardiac Dominance:** In about 10-15% of cases, the posterior interventricular artery arises from the circumflex branch of the left coronary artery rather than the right coronary artery. This anatomical variant is termed **Left Dominance**.

> **Mnemonic for LCA Branches:**
> Remember the phrase **"LADies Circle"** to recall the two major branches of the Left Coronary Artery:
> *   **LAD** = **L**eft **A**nterior **D**escending 
> *   **Circle** = **Circum**flex Artery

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
