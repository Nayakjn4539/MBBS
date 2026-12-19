---
status: pending
tags: []
subject: Physiology
topic: Pregnancy
up: 1063
---

# Implantation

### Definition and Timing
Implantation is the critical process by which the [[blastocyst]] embeds itself into the endometrium of the [[uterus]] to establish a maternal-fetal connection for nutrient exchange and development.
*   **Normal Site:** Typically occurs on the dorsal wall of the body of the uterus.
*   **Timing:** Implantation is completed shortly after the blastocyst enters the uterine cavity and is supported initially by nutrient-rich endometrial cells before the placenta fully develops.

### Pre-Implantation Stages
Before implantation can occur, the fertilized ovum must undergo several morphological changes:
1.  **Cleavage:** The zygote undergoes rapid cell division, transitioning into a 2-cell stage, then a 4-cell stage.
2.  **[[Morula]]:** A solid ball of cells formed from further divisions.
3.  **Blastocyst:** The structure that ultimately implants into the uterine wall. 

> [!warning] Diagram Alert
> flow chart showing the stages of embryonic development from zygote to two cell to four cell to morula to blastocyst formation

### The Process of Implantation
The implantation process involves highly coordinated invasive mechanisms driven by the [[trophoblast]] (the outer cellular layer of the blastocyst):
*   **Differentiation:** Upon contact with the endometrium, the trophoblast differentiates into two distinct cellular layers:
    *   **Cytotrophoblast:** The inner, mononucleated cellular layer.
    *   **Syncytiotrophoblast:** The outer, multinucleated syncytial layer that is highly invasive.
*   **Invasion & Lacunar Stage:** The syncytiotrophoblast increases in size, invades the deeper layers of the endometrium, and begins to surround and erode maternal blood vessels. This erosion forms lacunae (spaces) that become filled with maternal blood.
*   **Villi Formation:**
    *   *Primary villi:* Extensions of the cytotrophoblast form and become covered by a layer of syncytiotrophoblast.
    *   *Secondary villi:* Formed when the extraembryonic mesoderm develops into the core of the villi.
    *   *Tertiary villi:* Established when the mesoderm gives rise to umbilical blood vessels within the core of the villus.
*   **Nutrition:** Immediately following implantation, the nutrient-rich endometrial cells (which form the decidua) supply the necessary nutrients for the early growth of the embryo. Later, this essential function is completely taken over by the fully formed placenta.

> [!warning] Diagram Alert
> cross section of the endometrium showing the blastocyst invading the tissue with differentiating cytotrophoblast and syncytiotrophoblast layers eroding maternal blood vessels

### Hormonal Changes Post-Implantation
*   Following successful implantation, the syncytiotrophoblast secretes **[[Human chorionic gonadotropin]]** (**hCG**).
*   hCG is crucial because it maintains the [[corpus luteum]], ensuring the continuous production of [[estrogen]] and [[progesterone]] necessary to sustain the pregnancy until the placenta takes over this function completely by 10-12 weeks of gestation.

### Clinical and Applied Physiology

| Condition | Description | Clinical Significance |
| :--- | :--- | :--- |
| **[[Ectopic pregnancy]]** | Implantation of the embryo at a site other than the normal uterine cavity. | >90% occur in the [[fallopian tubes]] (**tubal pregnancy**), but can also occur in the ovary or [[Peritoneal Fluid\|abdominal cavity]]. Causes high risk of tubal rupture and severe internal hemorrhage requiring surgical intervention. |
| **Placenta accreta** | The embryo burrows completely through the endometrium and the placenta adheres directly to the myometrium. | Associated with potentially life-threatening [[postpartum hemorrhage]] during delivery. |

**Mnemonic for Early Embryonic Stages (Pre-Implantation):**
**Z**ebras **M**ake **B**ig **I**mpressions
*   **Z**ygote
*   **M**orula
*   **B**lastocyst
*   **I**mplantation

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
