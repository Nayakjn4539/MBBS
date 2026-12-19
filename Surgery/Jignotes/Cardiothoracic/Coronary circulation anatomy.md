---
status: pending
tags: []
subject: Surgery
topic: Cardiothoracic
up: 206
---
### **Coronary Circulation Anatomy**

The myocardium is supplied by two main arteries: the **Right Coronary Artery (RCA)** and the **Left Coronary Artery (LCA)**. These arise from the aortic sinuses (sinuses of Valsalva) located just above the cusps of the aortic valve.

> [!warning] Diagram Alert
> Schematic of the Aortic Root showing the origins of the RCA and LCA from the coronary ostia

---

### **1. Left Coronary Artery (LCA)**

The LCA arises from the left posterior aortic sinus. It typically has a short main stem (Left Main Stem) before bifurcating into two major branches.

#### **A. Left Anterior Descending Artery (LAD)**
*   **Course:** Descends in the anterior interventricular groove towards the apex of the heart.
*   **Supply Territory:**
    *   Anterior wall of the left ventricle.
    *   Anterior two-thirds of the interventricular septum.
*   **Clinical Significance:**
    *   A tight stenosis in the LAD threatens the coronary supply to the **anterior wall** of the heart.
    *   It is often visible on multiplanar reformatted images during CT coronary angiography.

#### **B. Circumflex Artery (LCx)**
*   **Course:** Runs in the left atrioventricular (AV) groove, wrapping around the left margin of the heart.
*   **Supply Territory:**
    *   Lateral wall of the left ventricle.
    *   Left atrium.
*   **Branches:** Gives off obtuse marginal branches.

---

### **2. Right Coronary Artery (RCA)**

The RCA arises from the anterior aortic sinus. It passes anteriorly and to the right between the right auricle and the pulmonary trunk, descending vertically in the right AV groove.

#### **Major Branches:**
*   **Posterior Descending Branch (PDA):** Also known as the posterior interventricular artery. It runs in the posterior interventricular groove toward the apex.
*   **Posterior Left Ventricular Branch (PLV):** Supplies the posterior aspect of the left ventricle.

#### **Supply Territory:**
*   Right ventricle and right atrium.
*   **Inferior wall** of the heart (in right-dominant circulation).
*   Posterior one-third of the interventricular septum.
*   **Conduction System:** Usually supplies the Sinoatrial node (SA node) and Atrioventricular node (AV node).

> [!warning] Diagram Alert
> 3D volume rendered image of the heart showing the RCA giving off the PDA and PLV branches

---

### **3. Coronary Dominance**

Dominance is determined by which artery gives rise to the **Posterior Descending Artery (PDA)**.

*   **Right Dominance (approx. 85%):** The PDA arises from the Right Coronary Artery.
    *   *Note:* Serial stenoses in a **dominant** right coronary artery threaten the blood supply to the **inferior wall** of the heart.
*   **Left Dominance (approx. 10%):** The PDA arises from the Circumflex Artery.
*   **Co-dominance:** Both arteries contribute to the supply of the posterior septum.

---

### **4. Clinical & Surgical Applications**

#### **Imaging Modalities**
*   **CT Coronary Angiogram:** A non-invasive method providing multiplanar and 3D volume-rendered images to visualize arterial courses and calcification.
*   **Coronary Angiography:** Invasive imaging used to identify stenoses (narrowing) and threats to specific myocardial walls (e.g., anterior vs. inferior).
*   **Intravascular Ultrasound (IVUS):** Allows visualization of the vessel lumen and plaque characterization (e.g., calcified vs. non-calcified plaque) from *inside* the vessel.

#### **Surgical Considerations**
*   **Aortic Root Surgery:** In procedures involving the aortic root (e.g., **Bentall’s operation** for aortic root aneurysm), the aorta, annulus, and valve are resected. A critical step involves identifying the coronary ostia and reimplanting them into the composite graft to restore myocardial perfusion.
*   **Coronary Artery Bypass Grafting (CABG):** Conduits such as the long saphenous vein are harvested to bypass occluded coronary segments.

**Mnemonic for Supply Territories:**
*   **L**AD = **L**eft and **A**nterior.
*   **R**CA = **R**ight and **I**nferior (in **R**ight dominance).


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
