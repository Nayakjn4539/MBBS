---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 251
---

# Development of Arteries of Lower Limb

### General Principles of Lower Limb Arterial Development
* The lower limbs are initially supplied by lateral branches of the somatic intersegmental arteries that belong to the segments from which the limb buds take origin.
* These early vessels form an arterial plexus within the developing limb.
* As development proceeds, a single main vessel known as the axis artery emerges to run along the central axis of the limb, taking over the primary arterial supply.
* The mature vascular pattern is fully established by the end of the embryonic period.

### The Axis Artery of the Lower Limb
* The axis artery is primarily derived from the fifth lumbar intersegmental artery. 
* It is also described developmentally as being derived from the dorsal root of the umbilical artery.
* It initially runs along the dorsal aspect of the developing lower limb.

#### Adult Remnants of the Axis Artery
Much of the original axis artery disappears or becomes highly modified, while new arterial channels form to take over the major blood supply. In the adult, the remnants of the primary axis artery are represented by the following structures:
1. [[Inferior gluteal artery]].
2. Arteria comitans nervi ischiadici (a small artery accompanying the [[sciatic nerve]]).
3. Anastomosis of the profunda femoris.
4. Proximal part of the [[popliteal artery]] (specifically the segment above the level of the popliteus muscle).
5. Distal part of the peroneal artery.
6. Part of the plantar arch.

*Mnemonic to remember Axis Artery Remnants:*
**I** **A**m **P**roud to **P**op **P**erfect **P**lantars!
*   **I**nferior gluteal artery
*   **A**rteria comitans nervi ischiadici
*   **P**rofunda femoris (anastomoses)
*   **P**opliteal artery (proximal part)
*   **P**eroneal artery (distal part)
*   **P**lantar arch

### Formation of New Arteries (Ventral Aspect)
* The [[femoral artery]] is a completely new vessel that forms from the capillary plexus on the ventral aspect of the thigh.
* Proximally, the developing femoral artery establishes communication with the [[external iliac artery]] (which itself is a branch of the early axis artery).
* Distally, the femoral artery gets linked with the popliteal artery.
* The popliteal artery itself sprouts directly from the axis artery at the distal border of the [[popliteus]].

### Chronological Stages of Vascular Development

| Carnegie Stage | Developmental Event |
| :--- | :--- |
| **Stage 11–12** | First appearance of the lower limb bud. The lower limb axial artery arises from the fifth lumbar intersegmental branch of the [[aorta]]. |
| **Stage 13–16** | The axial artery courses through the lower limb bud towards the developing digital plate, where it branches into a terminal plexus (destined to form the future dorsal and plantar networks). |
| **Stage 16–17** | The axial artery is now formally described as the ischiadic artery proximally. As it progresses distally, it forms the popliteal profunda and interossea. |

> [!warning] Diagram Alert
> Stages of development of the arterial axis of the lower limb and its eventual adult remnants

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
