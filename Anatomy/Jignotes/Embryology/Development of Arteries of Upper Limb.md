---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 250
---

# Development of Arteries of Upper Limb

### General Principles of Limb Arterial Development
The limbs are supplied by the lateral branches of the somatic intersegmental arteries corresponding to the segments from which the limb buds originate. Initially, these vessels form a diffuse arterial plexus within the developing limb. As development progresses, each limb establishes a single primary axis artery that runs along its central axis. Other functional arteries develop later as branches from this main axis artery or as new vessel formations, which subsequently take over a significant portion of the arterial supply. Much of the original axis artery may eventually regress or disappear.

### The Axis Artery of the Upper Limb
*   **Origin:** The axis artery of the upper limb is formed by the seventh cervical intersegmental artery.
*   **Course:** It runs along the ventral axial line of the developing upper limb.
*   **Termination:** The artery terminates distally in the palmar capillary plexus of the hand.

> [!warning] Diagram Alert
> Flowchart showing the derivatives of the seventh cervical intersegmental artery forming the axis artery and its subsequent adult remnants

### Adult Derivatives of the Axis Artery
The embryonic axis artery persists in postnatal life as several major arteries of the upper limb. These include:
1.  [[Axillary artery]]
2.  [[Brachial artery]]
3.  Anterior interosseous artery
4.  [[Deep palmar arch]]

**Mnemonic to remember the derivatives of the upper limb Axis Artery:**
Just remember **A B A D** Artery!
*   **A** - Axillary artery
*   **B** - Brachial artery
*   **A** - Anterior interosseous artery
*   **D** - Deep palmar arch

### Development of Other Upper Limb Arteries
As the limb matures, secondary arteries sprout and form to supply the specialized structures of the forearm and hand:
*   **Median Artery:** The median artery develops as a branch sprouting from the anterior interosseous artery and grows distally to establish a communication with the palmar capillary plexus.
*   **Radial and Ulnar Arteries:** The radial artery and ulnar artery appear relatively late in embryonic development. They develop from the axis artery specifically at the elbow region. The ulnar artery subsequently communicates with the deep palmar plexus.
*   **Digital Arteries:** The digital arteries of the hand develop directly from the early palmar capillary plexus.

### Development of the Subclavian Arteries
Although the subclavian artery serves as the main trunk for the upper limb, its embryological origins differ on the right and left sides:
*   **Left Subclavian Artery:** This vessel is derived entirely from the main stem of the left seventh cervical intersegmental artery and the proximal part of its lateral division.
*   **Right Subclavian Artery:** The proximal part of the right subclavian artery is derived from the right fourth aortic arch. The distal part, however, shares a similar origin with the left side, arising from the right seventh cervical intersegmental artery.

### Summary of Arterial Derivatives

| Embryonic Precursor | Adult Arterial Derivative |
| :--- | :--- |
| **Seventh cervical intersegmental artery** | Axis artery of the upper limb, Left subclavian artery (entirely), Right subclavian artery (distal part) |
| **Axis artery** | Axillary artery, Brachial artery, Anterior interosseous artery, Deep palmar arch |
| **Right fourth aortic arch** | Right subclavian artery (proximal part) |
| **Anterior interosseous artery** | Median artery |
| **Palmar capillary plexus** | Digital arteries |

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
