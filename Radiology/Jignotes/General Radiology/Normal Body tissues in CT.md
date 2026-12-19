---
status: pending
tags: []
subject: Radiology
topic: General Radiology
up: 30
---

# Radiological Appearance of normal body tissues in CT

# Fundamentals of CT Density

## The Hounsfield Unit (HU) Scale
The basic principle of Computed Tomography (CT) is that the internal structure of an object can be reconstructed from multiple projections based on the linear attenuation of X-rays. The numerical value assigned to each tissue on a CT scan is known as the Hounsfield Unit (HU), which depends heavily on the mass density, electron density, and atomic number of the tissue. 

The Hounsfield scale is mathematically calibrated using water as the baseline. The attenuation value of pure water is fixed at exactly **0 HU**, while a pure vacuum or air is assigned a value of **-1000 HU**.

## Concept of Radiodensity
When interpreting CT scans, tissues are described based on how much they attenuate (block) the X-ray beam compared to the surrounding structures:
*   **Hyperdense (White):** Tissues with high HU values (e.g., bone, acute hemorrhage, contrast media) absorb more X-rays and appear bright white on the scan.
*   **Hypodense (Black/Dark):** Tissues with low HU values (e.g., air, fat, fluid) absorb fewer X-rays and appear dark grey or black.
*   **Isodense (Grey):** Tissues that have an identical or very similar attenuation value to the surrounding parenchyma, making them blend in.

***

# Radiological Appearance of Specific Body Tissues

## 1. Blood and Hemorrhage
The appearance of blood on a CT scan is highly dynamic and depends entirely on its state of coagulation and age. 
*   **Normal Flowing Blood:** Circulating blood in vessels typically measures around **+20 to +30 HU** and appears isodense to surrounding soft tissues.
*   **Acute Hemorrhage:** Freshly extravasated clotted blood is highly **hyperdense (bright white)** and measures around **+60 to +90 HU**. This high attenuation is not primarily due to the iron content, but rather the tightly packed hemoglobin molecules that aggregate during the process of clot retraction.
*   **Subacute and Chronic Hemorrhage:** As a hematoma ages and the hemoglobin breaks down, it loses its density. Over a few days to weeks (subacute phase), the blood becomes **isodense** to the surrounding tissue. In the chronic phase (months), the blood is entirely replaced by fluid and becomes a **hypodense (dark)** cystic area.

## 2. Fluids and Exudates
*   **Water and CSF:** Pure water is the gold standard for **0 HU**. Cerebrospinal fluid (CSF) is extremely close to pure water, typically measuring around **+15 HU**, and appears as a distinctly dark grey structure outlining the brain and spinal cord.
*   **Exudates and Pathological Fluids:** Simple transudates (like simple cysts or pleural effusions) hover close to 0 HU. However, proteinaceous fluids, thick purulent exudates, or infected collections will have slightly higher attenuation values (closer to +15 to +30 HU) due to their increased cellular and protein content.

## 3. Soft Tissues and Fat (Adipose Tissue)
*   **Fat:** Adipose tissue has a lower electron density than water, resulting in negative Hounsfield values ranging from **-50 to -100 HU**. On a CT scan, fat appears distinctly dark grey to nearly black. This radiolucency is highly beneficial in radiology because fat naturally outlines and defines the fascial planes between muscles and around organs, acting as a natural contrast agent.

## 4. Muscles and Solid Organs
*   **Skeletal Muscle:** Normal skeletal muscle typically measures between **+10 and +50 HU**. It appears as a homogenous light grey. Muscle bulk can be clearly delineated due to the contrasting dark bands of intramuscular and intermuscular fat. 
*   **Solid Organs (Brain):** In neuroimaging, the soft tissue of the brain shows subtle contrast. The grey matter (rich in cell bodies) has a slightly higher density (**~+40 HU**) compared to the white matter (**~+45 HU**), primarily because white matter contains more lipid-rich myelin, which slightly lowers its attenuation.

## 5. Bones
*   Bones possess a high atomic number and immense mass density, making them the most hyperdense natural structures in the body.
*   **Cortical Bone:** The dense outer shell of the bone measures >+400 HU, frequently reaching **+1000 HU** or higher. It appears brilliantly white and sharply defined.
*   **Medullary (Cancellous) Bone:** The inner marrow cavity of the bone has a much lower density because it consists of a trabecular network interspersed with fat (yellow marrow) and blood-forming cells (red marrow). Consequently, the medullary cavity appears much darker and heterogeneous compared to the pristine white cortical rim.

## 6. Cartilages
*   **Uncalcified Cartilage:** Cartilaginous tissue (such as articular hyaline cartilage or fibrocartilage) is intrinsically not radiopaque. Its density is virtually identical to surrounding soft tissues and fluid. Therefore, on a standard non-contrast CT, pure cartilage blends into the joint spaces and is generally poorly delineated.
*   **Calcified Cartilage:** As a normal part of aging, or in pathological conditions like Calcium Pyrophosphate Deposition Disease (CPPD), the cartilage matrix accumulates calcium. Once calcified, the cartilage becomes highly hyperdense and is easily visible, often demonstrating classic patterns such as stippled or popcorn calcification.

***

# Quick Reference: Hounsfield Unit Table

| Tissue Category | Standard HU Value | Appearance & Characteristics |
| --- | --- | --- |
| **Air / Gas** | -1000 | <br> • Pitch Black (Hypodense) <br> • Serves as the absolute baseline for lowest density |
| **Lungs** | -200 to -800 | <br> • Very Dark Grey to Black <br> • Density varies based on inspiration and localized blood volume |
| **Fat (Adipose)** | -50 to -100 | <br> • Dark Grey <br> • Extremely useful for defining fascial planes and separating muscle groups |
| **Water & Pure Fluids** | 0 | <br> • Grey <br> • Standard calibration point for all CT scanners |
| **Solid Soft Tissues** | +10 to +50 | <br> • Light Grey <br> • Includes skeletal muscle, internal organs, and brain parenchyma |
| **Blood (Acute Clot)** | +60 to +90 | <br> • White (Hyperdense) <br> • Extreme density is caused by tightly packed hemoglobin molecules during clot retraction |
| **Bone & Calcification** | +400 to +1000+ | <br> • Brilliantly White (Highly Hyperdense) <br> • Cortical bone is much denser than the medullary cavity |

***

# Exam Mnemonic

To easily memorize the CT density scale in ascending order from the lowest (darkest) to the highest (brightest) Hounsfield Units, remember this silly phrase:

**A**iry **F**at **W**aiters **M**ake **B**loody **B**ones!

*   **A**iry = **Air** (-1000 HU)
*   **F**at = **Fat** (-50 to -100 HU)
*   **W**aiters = **Water** (0 HU)
*   **M**ake = **Muscle** (+10 to +50 HU)
*   **B**loody = **Blood** (+60 to +90 HU for acute clot)
*   **B**ones = **Bone** (+400 to +1000 HU)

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
