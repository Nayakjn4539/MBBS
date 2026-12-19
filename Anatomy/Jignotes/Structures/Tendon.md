---
status: pending
tags: []
subject: Anatomy
topic: Structures
up: 31
---

# Tendon

**Tendon** is a highly organized, specialized form of **[[dense regular connective tissue]]** that connects **[[skeletal muscle]]** to **[[bone]]**, transmitting mechanical forces to facilitate movement.

#### **Histological Features**
*   **Fibers:** Composed predominantly of **type I collagen fibers** packed in a compact, parallel array forming a distinct cord pattern.
*   **Appearance:** Under light microscopy, the bundles of **collagen fibers** exhibit a characteristic *wavy appearance* (crimp) when relaxed, allowing for initial stretch and tensile strength during muscle contraction.
*   **Cells:** Specialized fibroblasts called **tendinocytes** (or cells of tendon) are embedded between the collagen fibers. 
    *   *Morphology:* These cells are highly elongated and are strictly oriented along the long axis of the **collagen bundles**.

#### **Connective Tissue Sheaths**
To maintain structural integrity and allow for the passage of vessels and nerves, the tendon is compartmentalized by connective tissue sheaths:
*   **Endotendineum**: A delicate, vascular connective tissue layer that separates individual bundles (fascicles) of collagen fibers.
*   **Epitendineum**: A denser connective tissue sheath that covers the entire outer surface of the **tendon**.

> **Mnemonic for Tendon Sheaths:** 
> *“**EPI** is **EPI**c (covers the entire massive tendon), while **ENDO** is **IN** (goes inside to wrap individual bundles).”*

> [!warning] Diagram Alert
> Longitudinal and transverse microscopic sections of a tendon showing parallel collagen bundles, elongated tendinocytes, endotendineum, and epitendineum

#### **Anchoring and Protective Structures**
*   **Sharpey's fibers** (Perforating fibers): Thick connective tissue fibers that firmly anchor the tendon's collagen into the **[[periosteum]]** and matrix of the bone, ensuring a secure attachment.
*   **Synovial sheath**: In areas subject to high friction (e.g., back of the wrist, ankle), tendons are enveloped by a specialized double-layered synovial sac. It consists of a parietal layer and a visceral layer closely applied to the tendon, minimizing wear and tear.

#### **Clinical Anatomy and Pathology**

*   **Tenosynovitis**: Inflammation of the **tendon sheaths** enclosing the tendons (e.g., around the **peroneal muscles**), leading to pain and restricted movement.
*   **De Quervain's tenovaginitis**: A stenosing tenovaginosis affecting the common extensor sheath at the radial styloid, which contains the tendons of the **[[abductor pollicis longus]]** and **[[extensor pollicis brevis]]**. It causes painful limitation of active extension and passive flexion of the thumb.
*   **[[Ganglion cyst]]**: A simple, cystic swelling resulting from the mucoid degeneration of the **[[synovial sheaths]]** surrounding tendons, frequently presenting as a bump on the back of the wrist.
*   **Tendon rupture**: Sudden traumatic tearing of a tendon. For instance, the **tendo calcaneus** (Achilles tendon—the strongest tendon in the body) may rupture in athletes typically 5 cm above its insertion, resulting in an inability to perform plantar flexion.

#### **Histological Differential Diagnosis: Tendon vs. Fibrocartilage**
In practical slide identification, **tendon** and **[[fibrocartilage]]** can look very similar due to the dense parallel bundles of collagen fibers.

| Feature | Tendon | Fibrocartilage |
| :--- | :--- | :--- |
| **Tissue Type** | **Dense regular connective tissue** | Specialized **[[cartilage]]** mixed with dense regular CT |
| **Cellular Component** | **Tendinocytes** (elongated **fibroblasts**) | **Chondrocytes** (round/oval) |
| **Cell Arrangement** | Scattered tightly between collagen fibers | Arranged in distinct rows |
| **Surrounding Layer** | Covered by **Epitendineum** | Lacks a **[[perichondrium]]** |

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
