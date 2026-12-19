---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 194
---

# Development of Nail

**Origin and Early Formation**
The nails are specialized appendages of the skin that develop primarily from the surface ectoderm.

- During the **9th to 10th week** of intrauterine life, the ectoderm at the tips of the terminal segments of the digits undergoes localized thickening.
- This thickened zone of proliferative ectoderm forms the primary nail field (or flattened nail field).
- The primary nail field is initially bordered by proximal, distal, and lateral nail grooves and surrounded by U-shaped epidermal folds known as nail folds.

**Migration and Anatomical Consequences**

- The primary nail field initially forms at the extreme ventral tip of each developing digit.
- As development progresses, this field actively migrates from the tip onto the dorsal aspect of the digit.
- **_Clinical/Anatomical Pearl:_** Because the primary nail field migrates from the ventral (volar) side to the dorsal side, it pulls its nerve supply along with it. This embryological migration explains why the skin on the dorsal aspect of the terminal digits is innervated by the sensory nerves of the ventral aspect (e.g., palmar digital nerves and plantar digital nerves)!

> [!warning] Diagram Alert
> sagittal section of a developing digit showing the primary nail field migrating from the ventral tip to the dorsal aspect and the subsequent formation of the nail root matrix and plate

**Formation of Specific Nail Structures**
The subsequent differentiation of the primary nail field gives rise to the definitive structures of the adult nail unit:

- **Nail Bed and Matrix:** The original primary nail field ultimately forms the nail bed. A wedge of cells from the proximal groove grows diagonally and deeply into the underlying [[mesenchyme]] towards the terminal phalanx. The deeper cells of this proliferating wedge form the primordium of the germinal matrix (nail matrix).
- **Nail Plate:** The cells within the germinal matrix actively multiply and undergo transformation to form the hard nail substance or nail plate. The nail plate is embryologically homologous to the stratum lucidum of the skin.
- **Eruption:** By the **14th week**, the nail plate emerges from underneath the proximal nail fold and grows distally over the already keratinized nail bed.
- **Eponychium and Hyponychium:** Initially, a layer of stratum corneum covers the entire surface of the newly formed nail. Over time, this layer mostly disappears, leaving only a remnant over the proximal part of the nail plate, which is known as the eponychium (cuticle). The specialized epidermis located immediately below the free distal margin of the nail is termed the hyponychium.

### Summary of Embryological Derivatives

| Embryonic Structure                         | Adult Nail Derivative                               |
| :------------------------------------------ | :-------------------------------------------------- |
| Surface ectoderm                        | Entire nail unit                                |
| Primary nail field                      | Nail bed                                        |
| Proximal wedge of ectodermal cells      | Germinal matrix (Nail matrix)                   |
| Multiplied cells of the germinal matrix | Nail plate (corresponds to stratum lucidum) |
| Proximal remnant of stratum corneum     | Eponychium (Cuticle)                            |
| Epidermis below free distal margin          | Hyponychium                                     |

**Mnemonic to remember the formation sequence:**
**P**roliferating **M**atrix **P**roduces **E**very **H**ard **N**ail

- **P**rimary nail field
- **M**atrix (Germinal)
- **P**late (Nail)
- **E**ponychium
- **H**yponychium
- **N**ail unit completion

### Clinical Anomalies of Nail Development

- **Anonychia**: The congenital complete or partial absence of nails. This occurs when the primary nail field fails to develop or gets arrested in its early stages.
- **Nail Dysplasia**: Abnormal structural development, thickening, or overdevelopment of the nails. This is frequently observed as a component of broader genetic conditions involving generalized ectodermal defects (e.g., involving hair, teeth, and sweat glands).
- **[[Pachyonychia congenita]]**: A genetic keratin disorder resulting in grossly thickened nail plates due to abnormal epithelial-mesenchymal interactions during development.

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
