---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 960
---

# Osteochondroma

### Osteochondroma (Osteocartilaginous Exostosis)

**Osteochondroma** (also known as **osteocartilaginous exostosis**) is the most frequent benign bone tumour. It is characterized by a cartilage-capped bony outgrowth attached to the underlying skeleton. 

#### Epidemiology and Location
*   **Age:** Most commonly presents in the first three decades of life (peak incidence between **10 and 20 years** of age) during periods of active skeletal growth.
*   **Location:** Characteristically arises from the **metaphysis** of long bones. 
*   **Most common sites:** Lower end of the femur and upper end of the tibia (around the [[X-ray findings for lower limb#Knee Joint|knee joint]]), as well as the upper end of the humerus. 

#### Etiopathogenesis and Genetics
The lesion is essentially a developmental anomaly (often considered a hamartoma) thought to arise from the displacement of the lateral portion of the epiphyseal growth plate.

It occurs in two distinct clinical forms:
1.  **Solitary Osteochondroma:** The most common form, occurring sporadically.
2.  **Multiple hereditary exostoses**: An autosomal dominant condition characterized by the presence of multiple osteochondromas. 
    *   *Genetic mutation:* Associated with the inactivation or loss-of-function mutations in the **EXT1 gene** and **EXT2 gene**.

> **Mnemonic:** 
> Remember the **"M & E"** features of Osteochondroma:
> **M**etaphysis (location)
> **M**ushroom-shaped (gross appearance)
> **M**ultiple hereditary form (syndrome)
> **E**XT1 and **E**XT2 (genes involved)
> **E**xostosis (alternative name)

> [!warning] Diagram Alert
> mushroom shaped osteochondroma arising from the metaphysis of a long bone demonstrating continuous cortical and medullary cavities with the host bone

#### Morphology

The diagnosis of an osteochondroma requires correlation of its distinct macroscopic and microscopic features.

| Feature | Description |
| :--- | :--- |
| **Growth Pattern** | Protrudes exophytically from the bone surface. |
| **Base Configuration** | Can be **sessile** (broad-based) or **pedunculated** (having a narrow stalk). |
| **Gross Appearance** | Mushroom-shaped bony outgrowth. The outer surface is covered by a glistening, grey-white translucent cap of hyaline cartilage. |
| **Anatomic Continuity** | The outer cortical bone and the inner medullary cavity of the tumour are completely continuous with the cortex and marrow space of the host bone. |

##### Microscopic Features
Histologically, an osteochondroma mirrors the structure of a normal epiphyseal growth plate and is composed of three distinct layers from the outside in:
1.  **Outer Cap:** Formed by mature, benign hyaline cartilage. 
2.  **Intermediate Zone:** The deep surface of the cartilage cap undergoes active **endochondral ossification** (similar to a normal growth plate).
3.  **Inner Core (Stalk):** Composed of mature **lamellar bone** trabeculae with intervening spaces that contain normal, functional **bone marrow**.

#### Clinical Features & Complications
*   **Presentation:** Typically presents as a slow-growing, painless, palpable bony mass. 
*   **Mechanical Complications:** Though benign, the stalk may fracture, or the mass may cause pain by compressing adjacent structures like a peripheral nerve or blood vessel.
*   **Malignant Transformation:** Rarely, the cartilaginous cap can undergo malignant transformation into a **[[chondrosarcoma]]**. 
    *   *Risk:* Risk is low (< 1%) for solitary lesions but significantly higher (up to 10%) in patients with multiple hereditary exostoses.
    *   *Warning sign:* Rapid growth, pain, or sudden thickening of the cartilage cap in an adult after skeletal maturity should raise high suspicion for malignancy.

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
