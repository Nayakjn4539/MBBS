---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 839
---

# Superior Gluteal Artery

### Origin
The superior gluteal artery is the largest branch arising from the posterior division of the [[internal iliac artery]]. Occasionally, it may arise directly from the main trunk of the internal iliac artery alongside the inferior gluteal artery, or in some variant cases, from the internal pudendal artery. 

### Course and Relations
*   **Intrapelvic Course:** The artery initially runs backwards and pierces the pelvic fascia. It passes posteriorly above the first sacral nerve.
*   **Exit from Pelvis:** It leaves the pelvic cavity to enter the gluteal region by passing through the greater sciatic foramen. 
*   **Relation to Piriformis:** A key anatomical landmark is that the superior gluteal artery emerges strictly **above** the piriformis muscle. 

> [!warning] Diagram Alert
> Course of the superior gluteal artery exiting the greater sciatic foramen above the piriformis muscle, showing its terminal branches

### Branches and Distribution
The superior gluteal artery is a major vascular supply for the gluteal region:
*   **Muscular Branches:** It primarily provides oxygenated blood to the bulky *gluteus maximus* muscle. 
*   **Cutaneous Branches:** It supplies the skin overlying the gluteal muscles.

### Anastomoses
The superior gluteal artery plays a vital role in the collateral circulation of the lower limb, ensuring blood supply to the head of the femur and posterior thigh if major vessels are compromised.
*   **Trochanteric Anastomosis:** A descending branch of the superior gluteal artery joins the trochanteric anastomosis situated near the trochanteric fossa. Here, it connects with the ascending branch of the medial circumflex femoral artery and the descending branch of the inferior gluteal artery. 
*   **Anastomosis around the Anterior Superior Iliac Spine:** Branches of the artery travel laterally to anastomose around the anterior superior iliac spine.
*   **Posterior Thigh Anastomotic Chain:** The gluteal arteries contribute to a longitudinal anastomotic chain on the posterior aspect of the thigh by communicating with the terminal branches of the medial circumflex femoral artery. 

### Surface Marking
The projection of the superior gluteal artery on the surface of the skin can be identified using the following bony landmarks:
1.  Mark **Point 1** at the posterior superior iliac spine.
2.  Mark **Point 2** at the apex of the greater trochanter of the femur.
3.  Draw a line connecting Point 1 and Point 2. The superior gluteal artery enters the gluteal region exactly at the **junction of the upper one-third and middle one-third** of this line.

### Mnemonic
To easily remember the branches of the posterior division of the internal iliac artery, use the mnemonic **PILS**:
*   **P**osterior division gives off:
*   **I**liolumbar artery
*   **L**ateral sacral arteries
*   **S**uperior gluteal artery

To remember its exit pathway: **"Superior is Superior"** - The **Superior** gluteal artery exits the greater sciatic foramen **Superior** to the piriformis muscle.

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
