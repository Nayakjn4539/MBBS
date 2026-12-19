---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 942
---

# Basic Structure and Function of Bone

Bone is a specialized form of connective tissue that makes up the skeletal system. The human body consists of 206 bones that are continuously undergoing dynamic remodeling through a balance of bone formation and bone resorption throughout adult life.

#### Major Functions of Bone
The human skeleton is not merely a static structural framework; it performs multiple vital physiological and mechanical roles:
*   **Mechanical Support:** Provides the structural framework for the body.
*   **Protection:** Shields vital visceral organs (e.g., the skull protecting the brain, the rib cage protecting the heart and lungs).
*   **Locomotion:** Acts as levers for muscles to enable movement.
*   **Mineral Reservoir:** Plays a critical role in [[calcium homeostasis]] by storing calcium and phosphorus.
*   **Haematopoiesis:** The marrow cavity acts as the primary site for haematopoietic cell production (blood cell formation).

> **Mnemonic for Functions of Bone: "S-P-L-A-S-H"**
> **S**upport (Mechanical)
> **P**rotection of organs
> **L**ocomotion (Movement)
> **A**ccumulation of minerals (Calcium/Phosphate)
> **S**torage of marrow
> **H**aematopoiesis 

> [!warning] Diagram Alert
> structural anatomy of bone including compact and spongy types

#### Anatomical Classification of the Skeleton
Based on location, the skeleton is broadly divided into two categories:
1.  **Axial skeleton:** Includes the bones of the skull, vertebral column, sternum, and ribs.
2.  **Appendicular skeleton:** Includes the bones of the pectoral girdle, pelvic girdle, and limbs.

#### Macroscopic Structure (Bone Texture)
Based on the texture observed in cross-sections, bone tissue is categorized into two distinct morphological types:

| Feature | Compact Bone (Cortical Bone) | Spongy Bone (Trabecular / Cancellous Bone) |
| :--- | :--- | :--- |
| **Appearance** | Ivory-like, dense, and solid | Sponge-like with numerous cavities |
| **Microarchitecture** | Composed mainly of Haversian systems (secondary osteons) | Consists of an interconnected network of bony trabeculae |
| **Location** | Forms the hard outer shell (cortex) of bones | Located within the medullary cavity |
| **Cellular Arrangement**| Tightly packed | Exhibits lamellae with [[osteocytes]] resting between them |

#### Microscopic Structure: The Bone Matrix
The bone matrix is a composite material that gives bone its characteristic hardness and resistance to mechanical stress. It is divided into organic and inorganic components:

1.  **Organic Component ([[Osteoid]]):**
    *   Comprises **35%** of the bone matrix.
    *   Uncalcified matrix that appears eosinophilic on standard H&E staining.
    *   Consists predominantly of **Type I collagen** (95% of the organic matrix).
    *   Contains amorphous ground substance made of [[glycosaminoglycans]] and specific proteins like osteopontin.
2.  **Inorganic Component (Mineral):**
    *   Comprises **65%** of the bone matrix.
    *   Mainly composed of **calcium hydroxyapatite**.
    *   Serves as the body's primary reservoir for calcium.
    *   Appears basophilic and stains black with the von Kossa reaction (a special stain for calcium).

#### Cellular Components of Bone
While the matrix forms the bulk of the bone, the dynamic nature of bone relies on relatively small numbers of highly specialized cells.

*   **[[Osteoblasts]]:**
    *   *Function:* Synthesize and lay down the organic bone matrix (osteoid).
    *   *Morphology:* Uninucleate cells found abundantly lining the surfaces of new bone formation.
    *   *Clinical Marker:* The serum level of bone-related [[alkaline phosphatase]] is a reliable marker for osteoblastic activity (elevated during active bone growth, fracture repair, and [[Paget's Disease of Bone|Paget's disease]]).
*   **Osteocytes:**
    *   *Function:* Maintain the surrounding bone tissue and regulate mineral homeostasis.
    *   *Morphology:* These are essentially mature osteoblasts that have become trapped within the bone matrix they synthesized. They reside in small spaces known as lacunae.
    *   *Communication:* They connect and communicate with neighboring osteocytes via delicate dendritic processes extending through tiny tunnels called **canaliculi**.
*   **[[Osteoclasts]]:**
    *   *Function:* Responsible for bone resorption and breakdown.
    *   *Origin:* Derived from the monocyte-macrophage system.
    *   *Morphology:* Large, multinucleated giant cells equipped with fine, finger-like cytoplasmic processes. 
    *   *Location:* They sit in specialized scalloped depressions on the bone surface known as **Howship's lacunae**.

> **Mnemonic for Bone Cells:**
> Osteo**B**lasts = **B**uild bone.
> Osteo**C**lasts = **C**rush / **C**onsume bone.
> Osteo**C**ytes = **C**ontinue to maintain bone.

#### Bone Formation and Resorption (Ossification)
Bone is never completely static; it is constantly turning over through a balanced process called **bone modelling**. Bone formation can occur via two distinct pathways:

1.  **Membranous ossification:** 
    *   Bone formation takes place directly from fibrous connective tissue (collagen).
    *   Typically seen in the development of certain flat bones (e.g., skull vault).
2.  **Endochondral ossification:** 
    *   Bone formation occurs through an intermediate cartilage model.
    *   Typically found in the metaphysis of long bones.

*Mechanism of Mineralization:*
Osteoblasts first secrete an uncalcified matrix (osteoid). After a delay of about 12-15 days, this matrix becomes mineralized (calcified). This delay results in the formation of osteoid seams at the calcification fronts. The coordinated actions of osteoblasts (depositing new bone) and osteoclasts (resorbing old bone) ensure structural integrity and calcium homeostasis throughout adult life.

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
