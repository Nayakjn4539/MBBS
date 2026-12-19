---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 525
---

# Arterial Supply of Heart

### General Features
* The heart is primarily supplied by the right and left coronary arteries, which are branches of the [[ascending aorta]].
* Blood flows through the coronary arteries predominantly during the **diastole** of the heart.
* Functionally, they behave as **functional end arteries**; although anatomical anastomoses exist, they are usually insufficient to compensate for sudden occlusions.

> [!warning] Diagram Alert
> course and branches of right and left coronary arteries on the sternocostal and diaphragmatic surfaces of the heart

### Right Coronary Artery (RCA)
**Origin:** Arises from the **anterior aortic sinus** of the ascending aorta.
**Course:** Passes forwards between the pulmonary trunk and the right auricle. It descends vertically in the right anterior atrioventricular (AV) groove. It then winds around the inferior border (acute margin) to reach the posterior AV groove, running towards the crux of the heart.

**Branches:**
1. **Right Conus Artery:** Supplies the infundibulum (outflow tract) of the right ventricle. In rare cases, it arises directly from the aortic sinus.
2. **SA Nodal Artery:** Supplies the Sinoatrial (SA) node in roughly **65% of individuals**.
3. **Right Anterior Ventricular Rami:** Supply the anterior surface of the right ventricle.
4. **Right Marginal Artery (Acute Marginal):** The largest anterior ventricular branch; runs along the inferior border of the heart towards the apex.
5. **Posterior Interventricular Artery (Posterior Descending Artery / PDA):** Runs in the posterior interventricular groove. It supplies the diaphragmatic surface of both ventricles and the **posterior 1/3 of the interventricular septum**.
6. **AV Nodal Artery:** Arises near the crux to supply the Atrioventricular (AV) node.

### Left Coronary Artery (LCA)
**Origin:** Arises from the **left posterior aortic sinus** of the ascending aorta.
**Course:** Passes between the pulmonary trunk and the left auricle. It is typically larger in caliber than the RCA and supplies a greater volume of myocardium. It has a short common trunk before bifurcating into its two major terminal branches.

**Branches:**
1. **Left Anterior Descending (LAD) / Anterior Interventricular Artery:** Descends in the anterior interventricular sulcus. It supplies the sternocostal surface of both ventricles and the **anterior 2/3 of the interventricular septum**.
    *   It gives off **Diagonal arteries** that supply the anterior surface of the left ventricle.
    *   It gives off **Septal branches** supplying the anterior septum.
2. **Circumflex Artery:** Winds around the left border of the heart and continues into the left posterior AV sulcus.
    *   It gives off the **Left Marginal Artery (Obtuse Marginal)**, which descends along the left border towards the apex.
    *   In roughly **35% of individuals**, the circumflex artery gives off the **SA Nodal Artery**.

### Comparison of Coronary Arteries

| Feature | Right Coronary Artery (RCA) | Left Coronary Artery (LCA) |
| :--- | :--- | :--- |
| **Origin** | Anterior aortic sinus | Left posterior aortic sinus |
| **Major Branches** | Conus, SA Nodal, Right Marginal, Posterior Interventricular (PDA) | LAD, Circumflex, Diagonal, Left Marginal |
| **Septal Supply** | Posterior 1/3 of the interventricular septum | Anterior 2/3 of the interventricular septum |
| **Nodal Supply** | SA Node (65%), AV Node, Bundle of His | Right and Left Bundle Branches, SA Node (35%) |

### Cardiac Dominance
Cardiac dominance is an anatomical concept determined by the origin of the **posterior interventricular artery (PDA)**.
*   **Right Dominance:** The PDA arises from the RCA. This is the most common pattern.
*   **Left Dominance:** The PDA arises from the Circumflex branch of the LCA.
*   **Balanced (Co-dominance):** Branches from both the RCA and LCA supply the posterior interventricular groove.

> **Mnemonics for Remembering Branches:**
> *   **RCA Branches:** **C**ats **S**ee **M**ice **P**laying **A**round (Conus, SA nodal, Marginal, Posterior interventricular, AV nodal).
> *   **LCA Branches:** **L**ions **A**lways **C**hase **D**ogs (Left marginal, Anterior descending, Circumflex, Diagonal).

### Applied Anatomy
*   **Myocardial infarction (Heart Attack):** Caused by sudden thrombosis or complete occlusion of a coronary artery leading to ischemic necrosis of the cardiac muscle. The LAD is the most commonly occluded vessel, often termed the "widow-maker".
*   **[[angina pectoris]]:** Incomplete obstruction or spasm of the coronary artery causes transient ischemia. It presents as agonizing pain in the precordial region that typically radiates down the medial side of the left arm and forearm. This occurs because cardiac pain afferents run with sympathetic nerves to spinal segments T1-T5, referring pain to the corresponding somatic dermatomes.
*   **Coronary Artery Bypass Grafting (CABG):** In cases of severe blockage, a surgical graft (such as the great saphenous vein or internal thoracic artery) is attached to bypass the obstructed segment, restoring blood flow to the distal myocardium.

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
