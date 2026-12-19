---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 80
---

# Periosteum 1

### General Features and Location

The [[periosteum]] is a thick, dynamic layer of fibrous connective tissue that covers the external surface of bones. 

**Exceptions to Periosteal Coverage:**
The periosteum completely surrounds the external aspects of the bone *except* in two specific anatomical locations:
*   At the sites of direct muscle attachments.
*   Over regions covered by articular cartilage (such as the articulating surfaces of synovial joints). 

*(Note: In a ground section of dried bone used for microscopic study, the periosteum, [[endosteum]], [[blood vessels]], and nerves are entirely absent.)*

> [!warning] Diagram Alert
> Cross-section of a long bone highlighting the outer periosteum, inner endosteum, and the marrow cavity

### Histological Layers of the Periosteum

Microscopically, the periosteum is composed of two distinct functional and structural layers:

1. **Outer Fibrous Layer**: 
   * Composed predominantly of dense, irregular collagen fibers.
   * Provides structural support and serves as a protective capsule for the underlying bone tissue.
   * Highly vascularized, containing the primary blood vessels, lymphatics, and nerve networks that supply the bone.

2. **Inner Cellular Layer (Osteogenic Layer)**:
   * Lies directly apposed to the external surface of the bone.
   * Contains osteogenic cells and osteoprogenitor cells.
   * Highly prominent and active in young, developing bone where it facilitates bone growth and remodeling. 
   * In mature bone, these cells remain in a resting state but reactivate during [[fracture healing]] to form new [[osteoblasts]].

*Mnemonic to remember the layers:* **O**uter **F**ibrous, **I**nner **C**ellular (**OFIC** - **O**ften **F**inds **I**nternal **C**ells).

### Vascular Supply and Communication

The periosteum is a highly vascular tissue. Its critical role in maintaining bone vitality is achieved through a complex network of communicating vessels. 
*   Blood vessels and lymphatic vessels originating from the periosteum penetrate the hard [[compact bone]] via obliquely oriented Volkmann's canals (perforating canals).
*   These canals subsequently connect with the vertically oriented Haversian canals located at the center of the osteons, ensuring continuous nutrient delivery to deeply embedded [[osteocytes]]. 

### Bone Anchoring: Sharpey's Fibers

A specialized feature of the periosteum is its mechanism for anchoring soft tissues to the rigid bone matrix.

*   **Normal Arrangement:** Usually, the collagen fibers within the periosteum are arranged parallel to the surface of the bone.
*   **At Attachment Sites:** At specific sites where ligaments and tendons attach, the collagen fibers alter their orientation, running obliquely or at right angles to the bone surface.
*   **Penetration:** These fibers extend directly into the extracellular matrix of the bone as **Sharpey's fibers** (also known as bone fibers or perforating fibers).
*   **Location:** They embed within the outer circumferential lamellae of the compact bone but *do not* enter the osteons.
*   **Function:** Sharpey's fibers provide an extremely strong, secure anchor. For instance, in the jaw, the Sharpey's fibers of the periodontal ligament secure the cementum of the tooth to the periosteum of the alveolar bone.

> [!warning] Diagram Alert
> Microscopic view demonstrating Sharpey's fibers penetrating from the periosteum into the outer circumferential lamellae of compact bone

### Clinical and Developmental Significance

| Function / Process | Description |
| :--- | :--- |
| **Appositional Growth** | Bone grows in thickness (width) through the multiplication of cells in the deeper, inner cellular layer of the periosteum. |
| **Endochondral Ossification** | During fetal development, upon the appearance of the primary center of ossification in the diaphysis, the periosteum lays down a ring of calcified bone on the surface of the cartilage model via intramembranous ossification. This newly formed structure is called the **periosteal collar**. |
| **Bone Viability** | Stripping or damaging the periosteum severely compromises the blood supply to the outer cortex of the bone, which can lead to localized necrosis and impaired fracture healing. |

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
