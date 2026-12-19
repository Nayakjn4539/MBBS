---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Nerves
up: 704
---

# Coccygeal Plexus

### Formation and Root Values

The coccygeal plexus is a small nerve network situated in the lower division of the pelvis. It is formed by the union of specific ventral rami from the lowest spinal nerves:

- **S4:** A small descending branch from the fourth sacral ventral ramus.
- **S5:** The entire fifth sacral ventral ramus.
- **Co1:** The minute coccygeal ventral ramus.

### Location and Course

The plexus forms and resides on the pelvic surface of the ischiococcygeus (coccygeus) muscle. The intricate pathway of its constituent roots is as follows:

1.  **S5 Pathway:** The fifth sacral ventral ramus emerges from the sacral hiatus, curves around the lateral margin of the sacrum just inferior to the sacral cornu, and pierces the ischiococcygeus muscle inferiorly to reach its pelvic surface.
2.  **Union with S4:** On the pelvic surface of the ischiococcygeus, S5 is joined by the descending branch of the S4 ventral ramus.
3.  **Co1 Pathway:** The minute coccygeal ventral ramus emerges from the sacral hiatus, curves around the lateral margin of the coccyx, and pierces the ischiococcygeus to enter the pelvic cavity.
4.  **Final Plexus Formation:** The descending S4-S5 trunk joins the Co1 ramus on the pelvic surface of the muscle to complete the formation of the coccygeal plexus.

### Branches and Distribution

The primary output of the coccygeal plexus consists of a few fine filaments collectively known as the **anococcygeal nerves**.

- **Course of Branches:** These fine filaments travel distally and pierce the [[sacrotuberous ligament]].
- **Sensory Distribution:** They supply the small area of skin overlying the coccyx (tailbone) and the immediately adjacent perianal region.

### Summary Table of the Coccygeal Plexus

| Feature                | Anatomical Description                                                           |
| :--------------------- | :------------------------------------------------------------------------------- |
| **Root Value**         | S4 (descending branch), S5, Co1                                                  |
| **Location**           | Pelvic surface of the ischiococcygeus (coccygeus) muscle                         |
| **Key Branches**       | Anococcygeal nerves                                                              |
| **Structures Pierced** | Ischiococcygeus (by S5 and Co1), Sacrotuberous ligament (by anococcygeal nerves) |
| **Innervation**        | Sensory supply to the skin in the region of the coccyx                           |

> [!warning] Diagram Alert
> formation and branches of the coccygeal plexus on the pelvic surface of the coccygeus muscle

### Mnemonic

To easily remember the roots and the main branch of the coccygeal plexus, use: **"S**imply **4** **5** **Co**conuts for **Ano**nymous."

- **S**imply **4** = **S4**
- **5** = **S5**
- **Co**conuts = **Co1**
- **Ano**nymous = **Ano**coccygeal nerves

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
