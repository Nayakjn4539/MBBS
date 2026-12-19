---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 632
---

# Testicular Arteries

### Origin and Root
* **Source:** The testicular arteries are paired vessels that arise directly from the anterior aspect of the [[abdominal aorta]].
* **Vertebral Level:** They originate at the level of the **L2 vertebra**, just inferior to the origin of the renal arteries.

### Anatomical Course
The testicular arteries travel a long distance from the upper abdomen down to the scrotum. Their general descent is inferolateral, passing under the parietal peritoneum and coursing along the [[psoas major]] muscle towards the pelvic brim.

#### Laterality and specific relations
The descent of the right and left arteries involves distinct anatomical relations in the posterior abdominal wall:

| Feature | Right Testicular Artery | Left Testicular Artery |
| :--- | :--- | :--- |
| **Passes Anterior to** | Inferior vena cava | - |
| **Passes Posterior to** | Middle colic artery, ileocolic artery, terminal ileum | Inferior mesenteric vein, left colic artery, descending colon |

#### Pelvic and Inguinal Course (Both Sides)
As both the right and left testicular arteries reach and enter the pelvic region, they share identical relations:
1. They course *anterior* to the genitofemoral nerves, ureters, and external iliac arteries.
2. They enter the **deep inguinal ring** and become a core constituent of the ipsilateral [[spermatic cord]].
3. They traverse the entire length of the inguinal canal to ultimately reach the scrotum.

> [!warning] Diagram Alert
> course and relations of the right and left testicular arteries from the abdominal aorta to the deep inguinal ring

> **Mnemonic:** 
> To remember the critical structures the testicular artery crosses *anteriorly* just before entering the deep inguinal ring, think of a **GUE**st entering the pelvis:
> **G** - **G**enitofemoral nerve
> **U** - **U**reters
> **E** - **E**xternal iliac artery

### Branches and Distribution
Although primarily destined for the male gonads, the testicular arteries give off several important branches along their descent:
* **Ureteric Branches:** Proximally, the artery supplies the upper and middle segments of the ureter. 
* **Epididymal Branches:** Distally, as it approaches the [[testis]], it gives off branches that supply the head, body, and tail of the epididymis.
* **Testicular Branches:** At the upper pole of the testis, the main trunk divides into one or more internal testicular arteries and an inferior testicular artery. These branches pierce the tunica albuginea at the mediastinum of the testis and ramify extensively within the vascular layer (tunica vasculosa) to supply the testicular parenchyma. 

### Clinical Anatomy & Variations
* **Anatomical Variations:** The exact origin, number of branches, and anatomical course of the testicular arteries are known to present significant individual variations.
* **Branching Variability:** The specific level at which the artery divides to supply the epididymis and the testis is highly variable. In a majority of cases (31–88%), this terminal branching occurs prematurely while the artery is still traversing the inguinal canal.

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
