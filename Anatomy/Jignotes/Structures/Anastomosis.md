---
status: pending
tags: []
subject: Anatomy
topic: Structures
up: 40
---
# Anastomosis

### Definition and Basic Concept

An Anastomosis is a precapillary or postcapillary communication between neighbouring [[Blood vessels]]. They are crucial for maintaining adequate Collateral circulation to tissues when a primary supplying vessel becomes obstructed or injured. 

> [!warning] Diagram Alert
> Types of vascular anastomoses including arterial, venous, and arteriovenous shunts

### Types of Anastomoses

#### 1. Arterial Anastomoses
Communications that occur between arteries. These can be further divided into:
*   **Actual Arterial Anastomoses:** Direct physical connections between adjacent arteries, ensuring robust collateral blood flow. Commonly seen around joints (e.g., [[Elbow joint]], [[Knee joint]], and [[Scapula]]).
*   **Potential Arterial Anastomoses:** Communications that take place between Terminal arterioles. Under normal conditions, these vessels are narrow, but they can dilate gradually to provide collateral circulation if a main artery is slowly occluded. However, sudden occlusion may lead to [[Tissue necrosis]] because the anastomoses fail to compensate quickly enough. Examples include the Coronary arteries and cortical branches of the Cerebral arteries.

#### 2. Venous Anastomoses
Communications between veins or venous tributaries. These are generally more abundant than arterial anastomoses. 
*   **Examples:** The Dorsal venous arches of the hand and foot.

#### 3. Arteriovenous (AV) Anastomoses (Shunts)
An Arteriovenous shunt directly connects an arteriole to a venule, effectively bypassing the Capillary network.
*   **Function:** Helps to divert blood away from capillaries (acting as a short-circuit) to regulate temperature or local hemodynamics.
*   **Locations:** Skin of the fingertips, nose, lips, and the erectile tissues of the [[Penis]] and [[Clitoris]].

---

### Major Anastomotic Networks in the Body

#### Portosystemic (Portocaval) Anastomoses
These are vital routes of collateral circulation that connect the Portal venous system with the systemic venous system (caval system). In cases of [[Portal hypertension]] (often due to Cirrhosis of liver), these anastomoses dilate significantly. 

| Location | Portal Tributary | Systemic Tributary | Clinical Sign (if dilated) |
| :--- | :--- | :--- | :--- |
| **Lower end of Esophagus** | Left gastric vein | Esophageal veins (Azygos/Hemiazygos) | [[Esophageal varices]] (leads to dangerous hematemesis) |
| **Lower end of [[Rectum]]** | Superior rectal vein | Middle and inferior rectal veins | Internal [[Hemorrhoids]] (Piles) |
| **[[Umbilicus]]** | Paraumbilical veins | Superior & inferior epigastric veins | Caput medusae |
| **Bare area of [[Liver]]** | Portal venous branches | Systemic veins of diaphragm | Silent retroperitoneal varices |

*Mnemonic to remember major Portosystemic sites:* **"C-U-R-E"**
**C** - **C**olon/Retroperitoneal areas
**U** - **U**mbilicus
**R** - **R**ectum
**E** - **E**sophagus

#### Anastomoses Around Joints and Bones
These networks protect the distal blood supply when joints bend or if a major limb vessel is compromised.
*   **Anastomoses around Scapula:** An arterial network occurring in the subscapular, supraspinous, and infraspinous fossae. It connects the 1st part of the Subclavian artery (via Suprascapular artery and transverse cervical artery) with the 3rd part of the [[Axillary artery]] (via Circumflex scapular artery). This maintains blood supply to the upper limb if the proximal axillary artery is blocked.
*   **Cruciate and Trochanteric Anastomoses:** Located in the gluteal region and back of the thigh. They connect branches of the [[Internal iliac artery]] (superior and inferior gluteal arteries) with the [[External iliac artery]]/[[Femoral artery]] system (medial and lateral circumflex femoral arteries). This provides an alternate path for blood flow to the lower limb if the femoral artery is occluded.
*   **Anastomoses around the Elbow and Knee:** Complicated arterial networks (superficial and deep) that guarantee blood flow during prolonged joint flexion.

#### Cerebral Anastomoses
*   **[[Circle of Willis]] (Circulus Arteriosus):** A hexagonal arterial circle situated at the base of the brain in the interpeduncular fossa. It is formed by the anastomoses of the Anterior cerebral arteries, terminal parts of the Internal carotid arteries, Posterior communicating arteries, and posterior cerebral branches of the [[Basilar artery]]. It equalizes blood pressure to the brain and provides alternative routes if a major neck artery is occluded.

---

### Clinical Significance of Anastomoses

1.  **Protective Collateral Circulation:** The primary benefit of an anastomosis is providing an alternative vascular route. For instance, the scapular anastomosis can save the upper limb if the subclavian artery is ligated.
2.  **Pathological Dilation:** In diseases like Portal hypertension, normal portosystemic anastomoses engorge, creating life-threatening varices (e.g., ruptured Esophageal varices).
3.  **End Arteries:** Vessels that do *not* have effective functional anastomoses with neighboring vessels are known as End arteries (e.g., Central artery of retina, Striate arteries of the internal capsule). Blockage of an end artery inevitably leads to rapid [[Infarction]] or Ischemic necrosis of the supplied tissue (e.g., sudden blindness or a major stroke). 

---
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
