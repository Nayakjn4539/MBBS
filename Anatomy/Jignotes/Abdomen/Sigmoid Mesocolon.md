---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 587
---

# Sigmoid Mesocolon

### General Features
The sigmoid mesocolon is a triangular (Greek 'S' shaped) fold of [[peritoneum]] that suspends the [[sigmoid colon]] from the pelvic wall. 
*   **Continuity:** It is the distal continuation of the left mesocolon. 
*   **Termination:** At the rectosigmoid junction, it continues distally into the pelvis as the mesorectum.

### Attachments of the Root
The root of the sigmoid mesocolon is characteristically shaped like an **inverted 'V'**. It attaches to the posterior abdominal and pelvic walls along the following landmarks:

*   **Apex:** Lies over the left ureter at the point where the left common iliac artery terminates (bifurcates).
*   **Left limb:** Runs obliquely downwards, attaching along the upper half of the left external iliac artery.
*   **Right limb:** Extends downwards and medially from the apex across the posterior pelvic wall, ending in the median plane at the level of the third sacral vertebra (S3).

> [!warning] Diagram Alert
> inverted V shaped root of the sigmoid mesocolon showing the apex over the ureter and the attachments of the left and right limbs

### Contents
The sigmoid mesocolon contains branches derived from the [[inferior mesenteric artery]], along with their accompanying veins, autonomic nerves, and lymphatics. The contents are distributed within the limbs of the inverted 'V' root as follows:

| Anatomical Limb | Major Vascular Contents |
| :--- | :--- |
| **Left limb** | Sigmoid vessels (arteries and veins) |
| **Right limb** | superior rectal vessels (the direct continuation of the inferior mesenteric artery) |

*In addition to these vessels, the mesocolon houses the corresponding autonomic nerve plexuses, lymphatic vessels, and sigmoid lymph nodes.*

> **Mnemonic for Contents:**
> Remember **SL-SR** to match the vessels to the limbs!
> **S**igmoid vessels in the **L**eft limb.
> **S**uperior **R**ectal vessels in the Right limb.

### Surgical Anatomy and Relations
*   **Posterior Relations & Protection of the Ureter:** The left gonadal vessels and left ureter lie deep to the sigmoid mesocolon. 
*   **Surgical Resection:** Crucially, the gonadal vessels and ureter are located within a distinct fascial plane (the inferior extension of the renal fascia) that is entirely separate from the sigmoid mesocolon itself. Because of this separate fascial plane, a surgeon can easily recognize and elevate the sigmoid mesocolon away from the posterior abdominal wall during a bowel resection, protecting the underlying ureter and gonadal vessels from inadvertent injury.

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
