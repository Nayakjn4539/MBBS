---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 299
---

# Radial Bursa

**Definition and Overview**
The radial bursa is an elongated, specialized synovial sheath located in the wrist and hand. It serves as a lubricating tunnel that exclusively envelopes the tendon of the [[flexor pollicis longus]] muscle as it travels through the [[carpal tunnel]] towards the thumb. 

**Extent and Course**
*   **Proximal Boundary:** Superiorly, the radial bursa begins in the distal forearm just proximal to the [[flexor retinaculum]]. At this level, it is coextensive (starts at roughly the same level) with the larger common flexor synovial sheath (also known as the ulnar bursa).
*   **Pathway:** It passes deep beneath the flexor retinaculum through the carpal tunnel. 
*   **Distal Boundary:** The sheath continues uninterrupted along the palmar aspect of the thumb and extends all the way down to the insertion of the tendon at the distal phalanx of the thumb.
*   **Structural Independence:** The radial bursa is a separate, independent sheath from the ulnar bursa (which encloses the tendons of the [[flexor digitorum superficialis]] and [[flexor digitorum profundus]]). 

> [!warning] Diagram Alert
> diagram showing the volar aspect of the wrist and hand detailing the ulnar bursa, radial bursa, and digital synovial sheaths of the flexor tendons

**Key Relations**
*   **Fascial Spaces:** In the architecture of the deep palmar spaces, the tendon of the flexor pollicis longus and its enveloping radial bursa travel adjacent to the lateral palmar septum and help form the boundaries separating the deep [[thenar space]] and [[midpalmar space]].

**Clinical Anatomy**
*   **Spread of Infection:** Due to the continuous anatomical nature of the radial bursa from the tip of the thumb into the distal forearm, a localized infection of the thumb (such as a penetrating injury or tenosynovitis) can rapidly track proximally. This allows infections to easily spread into the wrist and potentially into the forearm space of Parona. 
*   **Carpal Tunnel Syndrome:** Because the radial bursa passes directly through the confined carpal tunnel, any inflammation, fluid accumulation, or swelling within this synovial sheath can increase pressure on the adjacent [[median nerve]], leading to or exacerbating [[carpal tunnel syndrome]].

| Feature | Radial Bursa | Ulnar Bursa |
| :--- | :--- | :--- |
| **Contents** | Tendon of flexor pollicis longus | Tendons of flexor digitorum superficialis and flexor digitorum profundus |
| **Distal Extent** | Reaches the distal phalanx of the thumb | Reaches the distal phalanx of the little finger (sheaths for digits 2, 3, and 4 are typically separate) |
| **Location in Wrist** | Deep to flexor retinaculum | Deep to flexor retinaculum |

**Mnemonic**
To remember the contents of the wrist bursae, remember that the bursae correspond to the bone on their respective sides:
*   **R**adial bursa is on the **R**adius side (Thumb) ➔ Wraps the flexor pollicis longus.
*   **U**lnar bursa is on the **U**lnar side (Little finger) ➔ Wraps the common finger flexors.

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
