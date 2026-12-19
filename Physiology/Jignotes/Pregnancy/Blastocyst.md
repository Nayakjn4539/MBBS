---
status: pending
tags: []
subject: Physiology
topic: Pregnancy
up: 1064
---

# Blastocyst

### Blastocyst Development and Formation

Following [[fertilization]], the single-celled zygote undergoes rapid mitotic divisions (cleavage) as it travels through the fallopian tube toward the [[uterus]]. The progression of these developmental stages includes:

*   **Two-cell stage**
*   **Four-cell stage**
*   **[[Morula]]**: A solid ball of cells.
*   **Blastocyst**: The hollow, fluid-filled developmental stage that forms from the morula prior to [[implantation]].

> [!warning] Diagram Alert
> flowchart showing the progression from zygote to two-cell stage, four-cell stage, morula, and finally the blastocyst

*Mnemonic for Cleavage Stages:* **Z**oos **M**ake **B**rilliant **E**xhibits ➔ **Zygote**, **Morula**, **Blastocyst**, **Embryo**.

### Components of the Blastocyst

The blastocyst is structurally differentiated into distinct cellular layers and an internal cavity:

| Component | Description & Function |
| :--- | :--- |
| **[[Trophoblast]]** | The outer cellular layer of the blastocyst. During implantation, it differentiates into the cytotrophoblast and the highly invasive syncytiotrophoblast to establish maternal blood connections. |
| **Embryoblast** | The inner cell mass that will eventually develop into the definitive embryo. |
| **Blastocele** | The fluid-filled central cavity of the blastocyst. |

### Implantation of the Blastocyst

Implantation is the critical process by which the blastocyst burrows into the endometrium (maternal uterine lining) to establish a pregnancy. 

*   **Usual Site:** The dorsal wall in the body of the uterus.
*   **Trophoblastic Differentiation:** The trophoblast differentiates into two distinct layers to facilitate invasion:
    1.  **Cytotrophoblast**: The inner, mononucleated cellular layer.
    2.  **Syncytiotrophoblast**: The outer, multinucleated layer that is highly invasive. It erodes maternal blood vessels to form lacunae filled with maternal blood, establishing early uteroplacental circulation.
*   **Decidual Response**: As implantation completes, nutrient-rich endometrial cells (forming the decidua) supply essential nutrients for the early growth of the embryo before the placenta fully develops and takes over this function. This robust uterine response also critically moderates and limits the highly invasive nature of the human syncytiotrophoblast.

> [!warning] Diagram Alert
> cross-section of a blastocyst implanting into the uterine wall, highlighting the trophoblast differentiating into cytotrophoblast and syncytiotrophoblast, and the formation of maternal blood lacunae

### Applied Physiology and Clinical Aspects

#### 1. [[Ectopic Pregnancy]]
*   Occurs when the blastocyst implants at a site other than the proper uterine cavity.
*   **Locations:** Most commonly (>90%) in the fallopian tube (known as a tubal pregnancy), but can also occur in the ovary or [[Peritoneal Fluid|abdominal cavity]].
*   **Pathophysiology:** Because the oviduct lacks a protective decidual response, the highly invasive syncytiotrophoblast burrows directly through the oviductal wall unhindered.
*   **Clinical Consequence:** Untreated cases lead to tubal rupture and catastrophic, life-threatening maternal hemorrhage. This requires immediate surgical intervention.

#### 2. Placenta Accreta
*   An abnormal implantation pathology where the embryo burrows completely through the endometrium and the placenta adheres directly to the myometrium (uterine muscle).
*   **Clinical Consequence:** Strongly associated with severe, life-threatening [[postpartum hemorrhage]].

#### 3. [[Human Immunodeficiency Virus#Contraception|Contraception]] (Prevention of Implantation)
*   **Intrauterine Contraceptive Devices ([[Family Planning Methods|IUCD]] / IUD)**: Metal (e.g., copper) or hormone-releasing plastic appliances introduced into the uterine cavity.
*   **Mechanism of Action**: While some mechanisms block sperm, IUDs largely act as a foreign body in the uterus, provoking cellular and biochemical inflammatory changes in the endometrium that effectively prevent blastocyst implantation.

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
