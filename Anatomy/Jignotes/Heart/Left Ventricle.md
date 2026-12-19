---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 519
---

# Left Ventricle

The left ventricle is the thick-walled, muscular pumping chamber of the heart that receives oxygenated blood from the left atrium and pumps it into the systemic circulation via the [[aorta]]. 

#### Position and External Features
*   **Apex:** Forms the entire apex of the heart.
*   **Borders:** Forms most of the left border (obtuse margin).
*   **Surfaces:** 
    *   Forms a small part of the sternocostal (anterior) surface.
    *   Forms the left surface.
    *   Forms the left two-thirds of the diaphragmatic (inferior) surface.
*   **Wall Thickness:** The walls of the left ventricle are approximately **three times thicker** than those of the right ventricle. This immense thickness is functionally required to pump blood against high systemic vascular resistance from the top of the head to the toes.

#### Internal Features 
The cavity of the left ventricle is divided into two main parts: a rough inflow tract and a smooth outflow tract.

**1. Inflow Tract (Lower Part)**
*   It is rough due to the presence of muscular ridges called **trabeculae carneae**.
*   **Embryological Origin:** Develops from the primitive ventricle.
*   **Trabeculae Carneae:** Arranged as ridges (elevations), bridges (fixed at both ends, free in the middle), and pillars (papillary muscles).
*   **papillary muscles:** Project into the ventricular cavity and attach to the cusps of the mitral valve via thin, strong fibrous cords called *chordae tendineae*. 
    *   *Anterior papillary muscle:* Attaches to the anterior and posterior cusps.
    *   *Posterior (or Inferior) papillary muscle:* Attaches to the anterior and posterior cusps.

**2. Outflow Tract (Upper Right Part)**
*   It is smooth-walled and is known as the **aortic vestibule**.
*   Forms the channel situated between the membranous part of the interventricular septum and the anterior (aortic) cusp of the mitral valve.
*   Leads superiorly to the aortic orifice.
*   **Embryological Origin:** Develops from the midportion of the *bulbus cordis*.

> [!warning] Diagram Alert
> coronal section of the heart showing the internal features of the left ventricle, highlighting the papillary muscles, chordae tendineae, mitral valve, and aortic vestibule

#### Valves Associated with the Left Ventricle
*   **Mitral (Bicuspid) Valve:** Guards the left atrioventricular orifice. It consists of two cusps:
    *   *Anterior (aortic) cusp:* Larger, separates the inflow and outflow tracts.
    *   *Posterior (mural) cusp:* Smaller.
*   **Aortic Valve:** Guards the aortic orifice. It consists of three semilunar cusps (right coronary, left coronary, and non-adjacent/posterior).

#### Blood Supply
*   **Arterial Supply:** 
    *   Predominantly supplied by the **Left Coronary Artery (LCA)** via its *anterior interventricular branch* (LAD) and *circumflex branch*.
    *   The posterior part of the diaphragmatic surface and the posterior one-third of the interventricular septum are supplied by the *posterior interventricular branch* of the **Right Coronary Artery (RCA)** (in right-dominant hearts).
*   **Venous Drainage:** Drained primarily by the **great cardiac vein**, **middle cardiac vein**, **posterior vein of the left ventricle**, and occasionally the *oblique vein of the left atrium*, which all empty into the coronary sinus.

#### Comparison: Left Ventricle vs. Right Ventricle

| Feature | Left Ventricle | Right Ventricle |
| :--- | :--- | :--- |
| **Wall Thickness** | Very thick (3x thicker) | Thinner |
| **Cross-sectional Shape** | Circular | Crescentic (wraps around the left ventricle) |
| **Pumping Destination** | Systemic circulation (entire body) | Pulmonary circulation (lungs only) |
| **AV Valve** | Mitral (Bicuspid) valve | Tricuspid valve |
| **Outflow Tract** | Aortic vestibule | Conus arteriosus (Infundibulum) |
| **Moderator Band** | Absent | Present (Septomarginal trabecula) |

#### Clinical Anatomy
*   **Ventricular Septal Defect (VSD):** The most common congenital heart defect. It frequently occurs in the thin *membranous portion* of the interventricular septum. Because the left ventricle has higher pressure, blood shunts from left to right, leading to right ventricular hypertrophy and pulmonary hypertension.
*   **Myocardial Infarction (MI):** The left ventricle is the most common site for a "heart attack" due to occlusion of the anterior interventricular artery (LAD), often called the "widow-maker". This leads to ischemia and necrosis of the left ventricular myocardium.
*   **Left Ventricular Hypertrophy (LVH):** Pathological enlargement and thickening of the left ventricular wall, commonly caused by chronic systemic hypertension or aortic valve stenosis, as the ventricle must work harder to eject blood.

#### Mnemonic
To easily remember which atrioventricular valve belongs to which side of the heart:
**LAB RAT**
*   **L**eft **A**trium = **B**icuspid (Mitral) valve
*   **R**ight **A**trium = **T**ricuspid valve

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
