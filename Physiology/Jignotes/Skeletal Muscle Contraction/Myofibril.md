---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Contraction
up: 80
---

# Myofibril

### Definition and Basic Characteristics
A myofibril is the basic, rod-like contractile unit of a skeletal muscle fiber. 
*   **Location & Quantity:** Each muscle fiber (myocyte) contains several hundred to several thousand parallel myofibrils suspended in the sarcoplasm.
*   **Dimensions:** They are typically 1 to 2 μm in diameter.
*   **Filament Composition:** A single myofibril is composed of approximately 1500 myosin filaments (thick filaments) and 3000 actin filaments (thin filaments) lying side by side. 

### The Sarcomere
The sarcomere is the fundamental structural and functional unit of the myofibril. 
*   It is defined as the portion of the myofibril located between two adjacent Z lines.
*   **Normal resting length:** 1.5 to 2.2 μm (average ~2 μm).
*   During [[Mechanism of Skeletal Muscle Contraction|muscle contraction]], the length of the sarcomere decreases as the Z lines are pulled closer together.

> [!warning] Diagram Alert
> Schematic diagram of a skeletal muscle sarcomere showing the arrangement of thick and thin filaments, including A band, I band, H zone, M line, and Z lines.

### Microscopic Structure and Striations
The characteristic cross-striations of skeletal muscle are due to the differences in the refractive indices of the various parts of the myofibril, creating alternating dark and light bands.

*   **A Band (Anisotropic Band):** 
    *   The dark band, approximately 1.5 μm in length.
    *   Contains the entire length of the thick myosin filaments and the overlapping portions of the thin actin filaments.
*   **I Band (Isotropic Band):** 
    *   The light band, approximately 1 μm in length.
    *   Contains only thin actin filaments (no myosin is present).
*   **Z Line (Zwischenscheibe / Z disc):** 
    *   A dense line that bisects the I band.
    *   Serves as the anchoring point for the thin actin filaments and transmits force across the myofibrils.
*   **H Zone (Hensen's Band):** 
    *   A lighter central region within the dark A band.
    *   Contains only thick myosin filaments (no actin overlap when the muscle is relaxed).
*   **M Line:** 
    *   A dark line in the exact middle of the H zone.
    *   Site of reversal of polarity of the myosin molecules; cross-connections here hold the thick filaments in their proper geometric array.

> **Mnemonic for Myofibril Bands:**
> *   **A** band is d**A**rk.
> *   **I** band is l**I**ght.
> *   **H** zone is a **H**ole (lighter region) in the dark band.
> *   **M** line is in the **M**iddle.
> *   **Z** line marks the end (like Z is the end of the alphabet).

### Protein Composition of the Myofibril
The structural integrity and contractile capabilities of the myofibril depend on three major categories of muscle proteins: contractile, regulatory, and attachment (structural) proteins.

| Protein Category | Specific Protein | Structure & Function |
| :--- | :--- | :--- |
| **Contractile Proteins** | [[Myosin]] (Type II) | Forms the thick filament. Consists of a bundle of molecules with globular heads (containing myosin ATPase and an actin-binding site), a neck (hinge), and a long tail. |
| | [[Actin]] (F-Actin) | Forms the thin filament. A double-helical polymer of G-actin molecules. Contains the active binding sites for the myosin head. |
| **Regulatory Proteins** | [[Tropomyosin]] | Double-helical protein that wraps around actin. At rest, it covers the active myosin-binding sites on the actin filaments, preventing contraction. |
| | [[Cardiac troponins\|Troponin]] | A complex of three subunits attached to tropomyosin. **Troponin I** inhibits actin-myosin interaction; **Troponin T** binds to tropomyosin; **Troponin C** binds calcium ions to initiate muscle contraction. |
| **Attachment / Structural Proteins** | Titin | The largest known protein. Extends from the Z line to the M line. Acts as a spring providing elasticity and provides a structural framework for thick filaments. |
| | Nebulin | Extends along the thin filament from the Z line and regulates the exact length of the actin filaments. |
| | Alpha-actinin | Anchors the thin actin filaments strongly to the Z line. |
| | Desmin | Binds adjacent Z lines together and links the myofibrils to the [[sarcolemma]] (plasma membrane). |
| | Dystrophin | Anchors the thin filaments to the extracellular matrix via the dystrophin-glycoprotein complex. Mutations cause [[Duchenne muscular dystrophy]]. |

### Sarcotubular System Organization Around the Myofibril
To ensure rapid and uniform [[excitation-contraction coupling]], each myofibril is intimately surrounded by a specialized membranous network:
1.  **Transverse Tubular System (T-tubules):** Invaginations of the sarcolemma that penetrate into the muscle fiber, typically located at the A-I band junctions in mammalian skeletal muscle. They transmit the [[action potential]] deep into the fiber.
2.  **Sarcoplasmic Reticulum (SR):** A specialized endoplasmic reticulum surrounding the myofibrils. The expanded ends bordering the T-tubules are the **terminal cisternae**, which store and release calcium ions via ryanodine receptors during contraction.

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
