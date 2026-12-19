---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 81
---

# Compact Bone

### General Features of Compact Bone
*   Compact bone is a dense, specialized type of [[connective tissue]] that lacks visible cavities on gross examination. 
*   It forms the diaphysis (tubular shaft) of long bones, the outer thin layer of the epiphysis, and the outer/inner tables of flat bones.
*   It provides tremendous mechanical strength, protection, and acts as a storehouse for [[calcium]] and phosphates.

### Microscopic Architecture: The Osteon (Haversian System)
The structural and functional unit of compact bone is the osteon or Haversian system.
> [!warning] Diagram Alert
> transverse and longitudinal sections of compact bone highlighting osteons, haversian canals, and volkmann's canals

*   **Haversian Canal (Central Canal):** Runs parallel to the long axis of the bone. In the living state, it contains [[blood vessels]], capillaries, nerves, lymphatics, and loose connective tissue.
*   **Concentric Lamellae:** Each Haversian canal is surrounded by 4 to 15 concentric layers of mineralized bone matrix called lamellae.
    *   *Fiber Arrangement:* Collagen fibers within a single lamella are parallel to each other, but run perpendicular to the fibers in adjacent lamellae (provides high tensile strength).
*   **Lacunae:** Small spaces situated between adjacent lamellae. Each lacuna houses a single mature bone cell known as an osteocyte.
*   **Canaliculi:** Fine, hair-like channels radiating from the lacunae. They contain the cytoplasmic processes of [[osteocytes]], allowing them to communicate via [[gap junctions]] and receive nutrients from the central canal.
*   **Cement Line:** A highly refractile, mineralized outer boundary enclosing each osteon. It lacks collagen fibers.

### Additional Lamellar Arrangements
Besides the concentric lamellae of the osteon, compact bone contains other lamellar structures:
1.  **Interstitial Lamellae:** Angular fragments of lamellar bone situated between intact osteons. These represent the remnants of older, eroded osteons resulting from continuous bone remodeling.
2.  **Circumferential Lamellae:** 
    *   **Outer circumferential lamellae:** Encircle the entire outer perimeter of the bone shaft, situated just deep to the [[periosteum]].
    *   **Inner circumferential lamellae:** Encircle the marrow cavity, situated just superficial to the [[endosteum]].

### Vascular Channels
*   **Volkmann's Canals (Perforating Canals):** Transversely or obliquely running channels that connect adjacent Haversian canals with each other, as well as with the periosteum and the marrow cavity.
*   *Key identifying feature:* Unlike Haversian canals, Volkmann's canals are *not* surrounded by concentric lamellae.

### Cells of Bone Tissue
Bone is a dynamic living tissue composed of five major cell types:

1.  **Osteoprogenitor Cells:** Spindle-shaped stem cells derived from [[mesenchyme]], resting on the endosteum and inner layer of periosteum. They differentiate into [[osteoblasts]].
2.  **Osteoblasts:** Cuboidal, bone-forming cells with basophilic cytoplasm. 
    *   *Function:* Synthesize organic matrix ([[osteoid]]) and secrete [[alkaline phosphatase]] (a clinical marker for bone-forming activity).
3.  **Osteocytes:** Mature bone cells trapped within lacunae. They maintain bone integrity and reside there for 10-20 years.
4.  **[[Osteoclasts]]:** Large, multinucleated, phagocytic cells derived from the monocyte-macrophage lineage. 
    *   *Function:* Responsible for bone resorption. They rest in shallow depressions on the bone surface called **Howship's lacunae** (resorption bays).
5.  **Bone-lining Cells:** Flat cells covering resting bone surfaces where active formation or resorption is not occurring.

> **Mnemonic for Bone Cells:**
> **O**steo**B**lasts **B**uild bone.
> **O**steo**C**lasts **C**onsume / **C**rush bone.
> **O**steo**C**ytes are the **C**itizens residing in the bone.

### Composition of Bone Matrix
The extracellular matrix of bone is heavily mineralized, making the tissue hard and rigid.

*   **Organic Component (35%):**
    *   **Fibers:** Predominantly **Type I collagen fibers** (90% of organic matrix), which provide tensile strength and resilience.
    *   **Ground Substance:** Consists of proteoglycans (chondroitin sulfate) and adhesive [[glycoproteins]] (e.g., osteocalcin, osteonectin).
*   **Inorganic Component (65%):**
    *   Mainly calcium and [[phosphorus]] in the form of **[[hydroxyapatite crystals]]**. Provides compressional strength and hardness.

### Bone Coverings
*   **Periosteum:** A tough, fibrous membrane covering the outer surface of the bone (except at articular surfaces and muscle attachments). It has an outer fibrous layer and an inner cellular (osteogenic) layer.
    *   **Sharpey's Fibers (Perforating fibers):** Thick bundles of collagen fibers from the periosteum that penetrate the outer circumferential lamellae to firmly anchor tendons and ligaments to the bone.
*   **Endosteum:** A thin, single-cell-thick membrane lining the inner marrow cavity, Haversian canals, and Volkmann's canals. It contains osteoblasts, osteoclasts, and osteoprogenitor cells.

### Transverse vs. Longitudinal Sections of Compact Bone

| Feature | Transverse Section (TS) | Longitudinal Section (LS) |
| :--- | :--- | :--- |
| **Haversian Canals** | Appear as circular or oval holes. | Appear as parallel tubes running lengthwise. |
| **Lamellae** | Arranged in distinct concentric rings around the central canal. | Appear as parallel bands running alongside the canals. |
| **Volkmann's Canals** | Run horizontally or obliquely, cutting across lamellae. | Run transversely or obliquely, connecting parallel Haversian canals. |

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
