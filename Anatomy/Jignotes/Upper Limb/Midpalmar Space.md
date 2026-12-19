---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 323
---

# Midpalmar Space

### Overview of the Midpalmar Space

The midpalmar space is one of the major deep fascial spaces of the hand. It is a triangular space situated deep within the inner (medial) half of the hollow of the palm. This space is clinically significant as it dictates the potential pathways for the spread of severe hand infections.

> [!warning] Diagram Alert
> cross-section of the palm showing the boundaries and relations of the midpalmar space, thenar space, and the intervening palmar septa

### Extent and Shape

- **Shape:** Triangular
- **Proximal Limit:** Distal margin of the [[flexor retinaculum]].
- **Distal Limit:** Distal palmar crease.

### Anatomical Boundaries

The borders of the midpalmar space are defined by thick fascial septa and surrounding musculature.

| Boundary              | Anatomical Structures                                                                                                                                                                                                                                                                 |
| :-------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Anterior (Roof)**   | [[Palmar aponeurosis]], [[superficial palmar arch]], [[flexor digitorum superficialis]] (FDS) and [[flexor digitorum profundus]] (FDP) tendons for the middle, ring, and little fingers (which are enclosed in the ulnar bursa), along with the 2nd, 3rd, and 4th [[lumbricals]]. |
| **Posterior (Floor)** | Fascia covering the interossei muscles and the 3rd, 4th, and 5th metacarpal bones.                                                                                                                                                                                            |
| **Lateral**           | Intermediate palmar septum (this structure completely separates the midpalmar space from the lateral [[thenar space]]).                                                                                                                                                           |
| **Medial**            | Medial palmar septum (separates the space from the hypothenar eminence).                                                                                                                                                                                                      |

_💡 **Mnemonic for Anterior Contents:** Remember **"3, 4, 5 keeps the Midpalmar alive"** — The space contains the flexor tendons and lumbricals for digits 3, 4, and 5 (Middle, Ring, and Little fingers)._

### Anatomical Communications

The midpalmar space is not a completely closed box; it communicates with surrounding regions, allowing the tracking of purulent material or hemorrhage:

- **Proximal Communication:** Passes deep to the flexor retinaculum to communicate with the forearm space of Parona (a rectangular space deep in the lower forearm, anterior to the [[pronator quadratus]]).
- **Distal Communication:** Passes along the fascial sheaths of the 2nd, 3rd, and 4th lumbricals (through the lumbrical canals) to communicate with the 2nd, 3rd, and 4th web spaces.

### Clinical Anatomy

- **Deep Palmar Abscess:** Infections in the midpalmar space can occur from direct penetrating trauma or secondary spread from a ruptured flexor tendon sheath (of the middle, ring, or little finger) or a primary infection in the web spaces.
- **Clinical Presentation:** Patients present with a loss of the normal concavity of the palm (which may bulge anteriorly), exquisite tenderness over the medial half of the palm, and intense pain upon passive extension of the middle, ring, and little fingers due to stretching of the inflamed tissues around the flexor tendons.
- **Pathways of Spread:** If left untreated, pus from a midpalmar space infection can easily track proximally into the forearm space of Parona or distally into the web spaces.
- **Surgical Drainage:** An abscess in the midpalmar space is typically drained via longitudinal incisions in either the 3rd or 4th web space, or by utilizing a combination of a transverse distal palmar incision with an oblique longitudinal extension to ensure maximum exposure while avoiding injury to the underlying neurovascular bundles.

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
