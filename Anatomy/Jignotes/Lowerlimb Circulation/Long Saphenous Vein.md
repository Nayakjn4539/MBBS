---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 830
---

# Long Saphenous Vein

### Origin and Formation
The **long saphenous vein** (also frequently referred to as the Great saphenous vein) is the longest and largest superficial vein of the lower limb. The term *saphes* translates to "easily seen".
*   **Formation:** It is formed on the dorsum of the foot by the union of the **medial end of the dorsal venous arch** and the **medial marginal vein** of the big toe.

### Course and Relations
The vein ascends superficially against gravity, traversing multiple regions of the lower limb:
1.  **At the Ankle:** It passes directly **anterior to the medial malleolus**.
2.  **In the Leg:** 
    *   In the lower one-third of the leg, it crosses the medial surface of the tibia obliquely with a backward inclination. 
    *   In the upper two-thirds, it ascends along the medial border of the tibia.
    *   Throughout the leg, it is accompanied by the **[[saphenous nerve]]**, which runs just anterior to the vein.
3.  **At the Knee:** It ascends to pass posteromedial to the medial condyles of the tibia and femur (about 7–10 cm posterior to the medial patellar border).
4.  **In the Thigh:** It inclines forwards and ascends along the anteromedial aspect of the thigh to reach the saphenous opening.

> [!warning] Diagram Alert
> course and tributaries of the long saphenous vein from the foot to the femoral triangle

### Termination
*   The vein terminates by piercing the **cribriform fascia** at the saphenous opening in the deep fascia of the thigh (fascia lata).
*   It drains directly into the **[[Femoral vein]]**.
*   The **saphenofemoral junction** is typically located in a 3 cm × 3 cm zone situated 1–4 cm lateral and 0–3 cm inferior to the pubic tubercle. 

### Tributaries
The long saphenous vein receives multiple venous tributaries along its extensive course.

| Region | Tributaries |
| :--- | :--- |
| **Foot (Commencement)** | Medial marginal vein |
| **Leg (Just below the knee)** | 1. Anterior vein of the leg (from the lateral side of the ankle)<br>2. Posterior arch vein (connects medial ankle perforators)<br>3. A communicating vein from the calf (connects with the small saphenous vein) |
| **Thigh** | 1. Accessory saphenous vein (drains the posteromedial thigh)<br>2. Anterior cutaneous vein of the thigh |
| **Just before termination** | 1. Superficial epigastric vein<br>2. Superficial circumflex iliac vein<br>3. Superficial external pudendal vein<br>4. Deep external pudendal vein |

*(Note: It is also connected to the thoracoepigastric vein along the anterolateral trunk, creating a vital collateral pathway between the superior and inferior vena cavae).*

### Valves and Perforators
*   **Valves:** The vein contains approximately **10 to 15 valves** that maintain unidirectional blood flow against gravity. A constant and clinically critical valve is located right at the saphenofemoral junction to prevent backflow from the deep system.
*   **Perforating Veins:** These "perforators" connect the superficial veins to the deep venous system. Blood is squeezed inward from superficial to deep through these vessels via the action of the calf muscle pump.
    *   *Thigh:* The adductor canal perforator connects it to the femoral vein.
    *   *Leg:* Upper medial, middle medial, and lower medial perforators connect the posterior arch vein to the posterior tibial veins.

### Clinical Anatomy
*   **[[Varicose veins]]:** Prolonged standing or incompetence of the valves (especially at the saphenofemoral junction or within the perforators) causes high pressure from deep veins to transmit outward to the superficial veins. This leads to dilated, tortuous, and engorged veins, which can eventually result in painful varicose ulcers.
*   **Venesection (Cut-down procedure):** In critical emergencies (e.g., severe shock or dehydration when peripheral veins collapse), the great saphenous vein is easily located and incised **anterior to the medial malleolus** for intravenous cannulation. *Caution:* The saphenous nerve lies strictly adjacent here and must be protected to prevent sensory loss along the medial border of the foot.
*   **Coronary Artery Bypass Grafting (CABG):** Due to its length and relatively few branches, segments of the vein are routinely harvested to bypass blocked coronary arteries. The vein segment must be *reversed* before grafting so that its internal valves do not obstruct arterial blood flow.
*   **Trendelenburg's Test / Perthes Test:** Clinical examinations utilized to check the competency of the valves at the saphenofemoral junction and the deep perforating veins.

### Mnemonic
To easily remember the course and features of the Great Saphenous Vein, remember the **6 M's**:
*   **M** – **M**edial end of dorsal venous arch (origin)
*   **m** – **m**edial marginal vein ends into it
*   **m** – lies anterior to the **m**edial malleolus
*   **m** – crosses **m**edial surface of tibia obliquely
*   **m** – runs behind **m**edial border of tibia to reach behind the knee
*   **m** – runs along **m**edial side of thigh to end in the saphenous opening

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
