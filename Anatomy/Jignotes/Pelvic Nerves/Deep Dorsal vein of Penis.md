---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Nerves
up: 706
---

# Deep Dorsal vein of Penis

### Anatomy and Location
The **deep dorsal vein of the penis** is a major midline vessel belonging to the intermediate venous drainage system of the male external genitalia. 
*   **Position:** It lies in the midline longitudinal groove between the two paired [[corpora cavernosa]]. 
*   **Fascial Covering:** It courses strictly deep to the deep penile fascia (*Buck's fascia*) and superficial to the [[tunica albuginea]]. 

### Course and Termination
*   **Proximal Course:** The vein courses proximally along the dorsum of the penis. As it reaches the root of the penis, it passes *inferior* to the [[pubic symphysis]] at the exact level of the suspensory ligament of the penis.
*   **Pelvic Entry:** It leaves the body of the penis at the crus to enter the pelvic cavity. 
*   **Termination:** Inside the pelvis, it runs deep to the endopelvic fascia and drains directly into the prostatic venous plexus. Blood from this plexus subsequently empties into the internal iliac veins.

### Tributaries and Drainage Area
The deep dorsal vein acts as the primary drainage route for the glans penis, corpus spongiosum, and the distal two-thirds of the penile body. 
*   **Emissary Veins:** Intermediate venules within the erectile tissue of the corpora cavernosa drain into a subtunical capillary plexus. This plexus gives rise to emissary veins that pierce the tunica albuginea obliquely.
*   **Circumflex Veins:** These emissary veins either drain directly into the deep dorsal vein or empty into circumflex veins (which wrap around the corpora cavernosa to eventually join the deep dorsal vein perpendicularly). 

### Important Relations
*   **Dorsal Neurovascular Bundle:** On the dorsum of the penis, the deep dorsal vein is flanked bilaterally by the dorsal arteries of the penis and the dorsal nerves of the penis. 
*   **Pelvic Fascia:** After passing the pubic symphysis, it travels deep to the endopelvic fascia and the lateral fascia of the prostate to merge with the prostatic venous network.

> **Mnemonic:** To remember the arrangement of the neurovascular bundle on the dorsum of the penis (from lateral to medial to lateral), remember **N-A-V-A-N**:
> **N**erve (Dorsal nerve) – **A**rtery (Dorsal artery) – **V**ein (Deep dorsal vein, strictly midline) – **A**rtery (Dorsal artery) – **N**erve (Dorsal nerve).

### Mechanism in Erection (Clinical Anatomy)
The anatomical positioning of the deep dorsal vein's tributaries is critical for the physiological mechanism of penile erection:
*   During neuropsychological stimulation, arterial dilation increases blood supply to the cavernous spaces.
*   As the erectile tissue expands and engorges with blood, it compresses the oblique emissary veins against the rigid and unyielding tunica albuginea.
*   This physical compression severely reduces venous return to the deep dorsal vein, trapping blood within the corpora cavernosa to initiate and maintain an erection (*veno-occlusive mechanism*).

> [!warning] Diagram Alert
> Cross-section of the body of the penis illustrating the midline deep dorsal vein deep to Buck's fascia, flanked by the dorsal arteries and nerves, and superficial to the tunica albuginea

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
