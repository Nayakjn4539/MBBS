---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 75
---

# Perichondrium

### Structure and Composition
The perichondrium is a specialized, well-vascularized layer of fibrovascular connective tissue that envelops the free surfaces of certain types of cartilage. Embryologically, it originates from the condensation of mesenchymal cells that surround the developing cartilage model. 

> [!warning] Diagram Alert
> histological cross-section of hyaline cartilage displaying the two distinct layers of the perichondrium overlying the cartilaginous matrix

Histologically, the perichondrium is divided into two distinct layers:

*   **Outer Fibrous Layer:** Composed of [[dense irregular connective tissue]] that contains abundant type 1 collagen fibers and fibroblasts. This layer is highly vascularized, containing capillaries and [[blood vessels]]. 
*   **Inner Cellular Layer (Chondrogenic Layer):** Lies directly adjacent to the cartilage matrix. It is highly cellular and contains undifferentiated osteoprogenitor cells and chondroblasts (cartilage-forming cells). These cells actively divide and give rise to new chondrocytes.

| Layer of Perichondrium | Composition | Primary Function |
| :--- | :--- | :--- |
| **Outer Fibrous Layer** | Type 1 collagen fibers, fibroblasts, capillaries | Structural support, anchoring, and providing nutrition via diffusion. |
| **Inner Cellular Layer** | Chondroblasts, mesenchymal stem cells | Generates new chondrocytes for cartilage expansion and repair. |

*Mnemonic:* To remember the layers from outside to inside, think **FC**: **F**ibrous (outer) comes before **C**ellular (inner).

### Distribution in Cartilage Types
The presence or absence of the perichondrium is a key defining histological and functional feature among the three main types of [[cartilage]].

*   **[[Hyaline Cartilage]]:** Generally **present**. However, it is definitively **absent** at articular cartilages (the surfaces of bones within synovial joints) and at sites where the cartilage is in direct contact with bone (e.g., epiphyseal plates).
*   **[[Elastic Cartilage]]:** Always **present**. It provides a robust outer boundary for structures like the pinna of external ear, [[epiglottis]], and auditory tube. 
*   **[[Fibrocartilage]]:** Always **absent**. Because fibrocartilage serves as a transitional zone between hyaline cartilage and a [[tendon]] or [[ligament]] (e.g., intervertebral discs, [[pubic symphysis]]), it lacks this investing layer.

### Functions and Clinical Significance

#### 1. Nutrition and Diffusion
Cartilage is a uniquely nonvascular (avascular) tissue. The survival of chondrocytes deep within the cartilage matrix depends entirely on the diffusion of oxygen and nutrients. The capillaries located within the outer fibrous layer of the perichondrium are the primary source of these nutrients, which diffuse through the highly hydrated ground substance to reach the cells.

#### 2. Cartilage Growth
The perichondrium facilitates growth, specifically **appositional growth**. 
*   **Appositional growth:** Occurs in mature cartilage where new cartilage matrix is added to the external surface of pre-existing cartilage. This is driven by the chondroblasts present in the inner cellular layer of the perichondrium.
*   *(Note: This is distinct from interstitial growth, which is the internal expansion of cartilage via the proliferation of existing chondrocytes within their lacunae).*

#### 3. Healing and Regeneration
Because true cartilage tissue lacks blood vessels, its intrinsic capacity for repair is extremely limited. However, injuries that involve the perichondrium (perichondral injuries) have a better prognosis. The rich vascular supply and presence of progenitor cells in the perichondrium allow it to easily repair defects by forming a connective tissue scar (dense connective tissue). 

> [!warning] Diagram Alert
> flowchart showing the sequence of cartilage repair: perichondral injury -> activation of inner cellular layer -> proliferation of fibroblasts and chondroblasts -> formation of dense connective tissue scar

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
