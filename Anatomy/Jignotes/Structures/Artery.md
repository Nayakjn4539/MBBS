---
status: pending
tags: []
subject: Anatomy
topic: Structures
up: 35
---

# Artery

### Overview of Arteries

An artery is a thick-walled, distributing blood vessel that carries blood away from the [[heart]] to various tissues of the body. 

*   **General Rule:** Arteries carry oxygenated blood.
*   **Exceptions:** The pulmonary artery and umbilical artery carry deoxygenated blood.
*   As arteries course away from the heart, they branch repeatedly like trees, progressively decreasing in caliber and increasing the relative amount of [[smooth muscle]] in their walls until they become microscopic arterioles.

### General Histological Structure

> [!warning] Diagram Alert
> transverse section of a typical artery demonstrating the three concentric layers tunica intima tunica media and tunica adventitia

The arterial wall is composed of three concentric layers or tunics. 

**Mnemonic:** Remember the layers from inside to outside with **"I M A"** (Intima, Media, Adventitia).

#### 1. Tunica Intima
*   The innermost layer of the blood vessel.
*   Lined by vascular endothelium (a single layer of [[simple squamous epithelium]]) resting on a basal lamina.
*   Contains a thin layer of subendothelial [[connective tissue]].
*   Bounded externally by the internal elastic lamina (a fenestrated sheet of elastin), which separates it from the next layer.

#### 2. Tunica Media
*   The middle and thickest layer of the arterial wall.
*   Composed primarily of concentrically arranged, spirally oriented smooth muscle fibers and elastic fibers.
*   The smooth muscle cells produce elastin, collagen, and ground substance.
*   Bounded externally by the external elastic lamina, which separates it from the outermost layer.

#### 3. Tunica Adventitia
*   The outermost layer, acting as a supportive and protective coat.
*   Composed predominantly of fibroelastic connective tissue containing collagen fibers and elastic fibers.
*   Contains the vasa vasorum (vessels of the vessels), which supply blood to the outer layers of the thick arterial wall.
*   Contains unmyelinated autonomic nerve fibers known as nervi vasorum.

### Classification of Arteries

Based on their size and the dominant tissue in the tunica media, arteries are classified into three major types:

#### 1. Elastic Arteries (Large or Conducting Arteries)
*   **Structure:** The tunica media is highly prominent and consists of 40 to 70 layers of fenestrated elastic lamellae interspersed with a few smooth muscle cells. The internal elastic lamina is often indistinguishable because it blends with the numerous elastic sheets of the media.
*   **Function:** The abundant elastic tissue allows these arteries to expand during cardiac systole and recoil during diastole. This recoil pushes blood forward, converting the pulsatile flow of the heart into a smoother, continuous flow (known as the Windkessel effect).
*   **Examples:** [[Aorta]], common carotid artery, subclavian artery, and [[pulmonary trunk]].

#### 2. Muscular Arteries (Medium-Sized or Distributing Arteries)
*   **Structure:** The tunica media contains more smooth muscle fibers and fewer elastic fibers compared to elastic arteries. Because of the reduced elastic tissue, the highly folded internal elastic lamina is distinctly visible. A prominent external elastic lamina is also often seen.
*   **Function:** They distribute blood to specific organs and regulate regional blood flow through vasoconstriction and vasodilation mediated by their smooth muscle.
*   **Examples:** Radial artery, ulnar artery, [[brachial artery]], and [[femoral artery]].

#### 3. Arterioles
*   **Structure:** Smallest visible branches (diameter of 10–100 µm). The tunica media contains only one to eight layers of smooth muscle cells.
*   **Function:** Act as the primary resistance vessels of the circulatory system. They control the flow of blood into the capillary bed. 

> [!warning] Diagram Alert
> comparison of histological transverse sections showing elastic artery muscular artery and arteriole walls

### Comparison of Artery and Vein

| Feature | Artery | [[Vein]] |
| :--- | :--- | :--- |
| **Function** | Carries blood away from the heart. | Carries blood toward the heart. |
| **Blood Type** | Usually oxygenated (except pulmonary). | Usually deoxygenated (except pulmonary). |
| **Location** | Mostly deeply situated. | Both superficial and deep. |
| **Wall Thickness** | Thick, rigid walls. | Thin, more collapsible walls. |
| **Lumen** | Narrow, patent, circular/oval. | Wide, irregular, often collapsed. |
| **Tunica Media** | Thicker than adventitia; lots of smooth muscle/elastin. | Thinner than adventitia; less smooth muscle. |
| **Internal Elastic Lamina** | Well-defined in small/medium arteries. | Absent or not well-defined. |
| **Valves** | Absent. | Present in many veins to prevent backflow. |

### Clinical Anatomy (Pathology of Arteries)

*   **[[Atherosclerosis]]:** A disease primarily affecting large and medium-sized arteries (e.g., coronary arteries, cerebral arteries). It is characterized by the accumulation of lipid vacuoles, cholesterol crystals, [[macrophages]], and smooth muscle cells within the tunica intima, forming an atheromatous plaque. This narrows the lumen and can lead to myocardial infarction or stroke.
*   **Arteriosclerosis:** A generalized age-related stiffening and loss of elasticity in the arterial walls, resulting in a variable reduction in blood supply and an increase in systolic [[blood pressure]].
*   **[[Aneurysm]]:** A localized, sac-like abnormal dilation of an arterial wall caused by structural weakness, often due to the replacement of elastic fibers with collagen fibers (seen in atherosclerosis, [[syphilis]], or [[Marfan syndrome]]).
*   **Arteritis:** Inflammation of an artery.
*   **[[Thromboangiitis obliterans]] (Buerger's disease):** An inflammatory condition affecting the small peripheral arteries of the legs. It is highly painful and typically presents in young males who are heavy smokers.
*   **[[Raynaud's phenomenon]]:** Spasmodic attacks of severe vasoconstriction of the small arteries in the fingers, leading to pallor, often triggered by cold.
*   **End Arteries:** Arteries that do not anastomose with their neighbors (e.g., central artery of retina). Blockage of an end artery leads to immediate local tissue death, known as an [[infarction]].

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
