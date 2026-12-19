---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 517
---

# Right Ventricle

### Gross Anatomy and Position

The right ventricle is the chamber of the heart that receives deoxygenated blood from the right atrium and pumps it into the pulmonary trunk to be oxygenated in the lungs.

*   **Location:** It forms the largest part of the anterior (sternocostal) surface of the heart.
*   **Borders and Surfaces:** 
    *   Forms the inferior border (acute margin) of the heart.
    *   Forms a small portion of the diaphragmatic (inferior) surface.
*   **Wall Thickness:** The wall of the right ventricle is about one-third the thickness of the left ventricle. This is because the pulmonary circulation requires much less pressure and resistance compared to the systemic circulation.
*   **Cavity Shape:** In a transverse section, the cavity of the right ventricle appears crescentic, wrapping around the circular left ventricle.

---

### Internal Features 

The interior of the right ventricle is divided into two distinct parts by a thick muscular ridge called the **supraventricular crest**. 

> [!warning] Diagram Alert
> internal features of the right ventricle showing trabeculae carneae, papillary muscles, and moderator band

#### 1. Inflowing Part (Rough Part)
The lower, inflowing part is rough due to the presence of muscular ridges and projections called [[trabeculae carneae]]. This part receives blood from the right atrium through the tricuspid valve. The trabeculae carneae are structurally classified into three types:

1.  **Ridges:** Fixed elevations along their entire length (e.g., the supraventricular crest).
2.  **Bridges:** Fixed at both ends but free in the middle. The most prominent bridge is the **moderator band** (septomarginal trabecula).
    *   *Location & Function:* It extends from the lower part of the interventricular septum to the base of the anterior papillary muscle. 
    *   *Significance:* It carries the right branch of the atrioventricular (AV) bundle of the cardiac conducting system, ensuring simultaneous contraction of the right ventricle wall.
3.  **Pillars (Papillary Muscles):** Cone-shaped muscles with their bases attached to the ventricular wall and their apices attached to the chordae tendineae (fibrous cords that tether the valve cusps). The right ventricle typically has three papillary muscles:
    *   *Anterior papillary muscle:* The largest and most prominent.
    *   *Posterior (inferior) papillary muscle:* Smaller and irregular.
    *   *Septal papillary muscle:* Usually divided into multiple small muscular nipples attached to the interventricular septum.

**Mnemonic for Types of Trabeculae Carneae:**
*To remember the structural forms of trabeculae carneae, think:* **R**eally **B**ig **P**illars
*   **R**idges
*   **B**ridges
*   **P**illars (Papillary muscles)

#### 2. Outflowing Part (Smooth Part)
The upper, outflowing part is smooth-walled and cone-shaped. 
*   It is known as the **infundibulum** (or conus arteriosus). 
*   It directs deoxygenated blood upwards into the pulmonary trunk.
*   The smoothness of this region prevents blood turbulence during ejection.

---

### Valves Associated with the Right Ventricle

*   **Right Atrioventricular (Tricuspid) Valve:** Guards the right atrioventricular orifice. It consists of three cusps (anterior, posterior/inferior, and septal). The cusps are tethered to the papillary muscles via the chordae tendineae to prevent eversion of the valve into the atrium during ventricular systole.
*   **Pulmonary Valve:** Guards the pulmonary orifice at the apex of the infundibulum. It consists of three semilunar cusps (anterior, right, and left). It lacks chordae tendineae and papillary muscles.

---

### Right Ventricle vs. Left Ventricle

| Feature | Right Ventricle | Left Ventricle |
| :--- | :--- | :--- |
| **Wall Thickness** | Thinner (approx. 1/3 of the left ventricle) | Much thicker (3 times thicker than the right) |
| **Cavity Shape (Cross-section)** | Crescentic | Circular |
| **Function** | Pumps deoxygenated blood to the lungs (pulmonary circuit) | Pumps oxygenated blood to the entire body (systemic circuit) |
| **Papillary Muscles** | Three (Anterior, Posterior, Septal) | Two strong muscles (Anterior, Posterior) |
| **Moderator Band** | Present | Absent |

---

### Blood Supply

*   **Arterial Supply:** 
    *   Primarily supplied by the **Right Coronary Artery (RCA)**, specifically through its right marginal branch and anterior ventricular branches. 
    *   The **Right Conus Artery** supplies the infundibulum.
    *   A portion of the anterior wall near the interventricular septum is supplied by the **Anterior Interventricular Artery** (Left Anterior Descending - LAD) from the left coronary artery.
*   **Venous Drainage:** 
    *   Drained primarily by the **Small Cardiac Vein** and **Anterior Cardiac Veins**. The anterior cardiac veins are unique as they drain directly into the right atrium rather than into the coronary sinus.

---

### Embryological Development

The right ventricle has a dual embryological origin corresponding to its rough and smooth internal features:
1.  **Rough inflowing part:** Develops from the **primitive ventricle**.
2.  **Smooth outflowing part (infundibulum/conus arteriosus):** Develops from the **mid-portion of the bulbus cordis** (conus).

---

### Clinical Anatomy

*   **Cardiac Trauma / Stab Wounds:** Because the right ventricle forms the majority of the anterior (sternocostal) surface of the heart, penetrating injuries to the anterior chest wall (e.g., stab wounds to the 3rd, 4th, or 5th intercostal spaces near the left sternal border) most commonly injure the right ventricle, leading to life-threatening cardiac tamponade.
*   **Right Ventricular Hypertrophy (RVH):** Conditions that increase pulmonary vascular resistance (e.g., pulmonary hypertension, pulmonary stenosis) force the right ventricle to pump against a higher pressure, causing its muscular wall to thicken significantly. 
*   **Fallot's Tetralogy:** A congenital heart defect characterized by four features: overriding aorta, ventricular septal defect, pulmonary stenosis, and resultant right ventricular hypertrophy.
*   **Cor Pulmonale:** Enlargement and failure of the right ventricle secondary to chronic lung disease (such as COPD or emphysema) that causes chronic pulmonary arterial hypertension.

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
