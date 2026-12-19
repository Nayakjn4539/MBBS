---
status: pending
tags: []
subject: Gynaecology
topic: Common Gynaecological Conditions
up: 128
---

### Physiology of Fertilization

**Definition**
Fertilization is the process of fusion of the male gamete (spermatozoon) and the female gamete (oocyte) to form a single cell called the zygote. This process marks the beginning of pregnancy.

**Site of Fertilization**
*   The fertilization usually occurs in the **ampulla** of the Fallopian tube.

**Time Table of Events**
*   **Ovum Viability:** 12–24 hours after [[ovulation]].
*   **Sperm Viability:** Approximately 48–72 hours in the female genital tract.
*   **Fertilization Window:** Most likely to occur if intercourse takes place within 48 hours before ovulation to about 15 hours after.

> [!warning] Diagram Alert
> Diagram showing the female reproductive tract, highlighting the ampulla of the fallopian tube as the site of fertilization and the path of sperm transport

### Pre-fertilization Events: Gamete Preparation

Before fertilization can occur, both gametes must undergo maturation changes.

#### 1. Sperm Preparation
Freshly ejaculated sperm are unable to fertilize oocytes. They must undergo two crucial changes within the female genital tract:

*   **Capacitation:**
    *   Occurs in the female genital tract.
    *   Involves the removal of the **glycoprotein coat** and seminal plasma proteins from the plasma membrane that overlies the acrosomal region of the spermatozoa.
    *   **Outcome:** Allows the sperm to undergo the acrosome reaction and become hypermotile.
*   **Acrosome reaction:**
    *   Occurs after binding to the zona pellucida.
    *   Release of enzymes necessary to penetrate the oocyte barriers:
        *   **Hyaluronidase**: To penetrate the corona radiata.
        *   **Acrosin** (trypsin-like substance): To penetrate the zona pellucida.

#### 2. Oocyte Preparation
*   The oocyte is arrested in **Metaphase of the Second Meiotic Division** at the time of ovulation.
*   It is surrounded by the **zona pellucida** and the **corona radiata**.

### The Process of Fertilization (Phases)

> [!warning] Diagram Alert
> Step-by-step diagram of sperm penetrating the ovum: 1. Penetrating corona radiata, 2. Binding to ZP3, 3. Acrosome reaction, 4. Membrane fusion, 5. Cortical reaction

The process involves the following sequential steps:

1.  **Penetration of the Corona Radiata:**
    *   Facilitated by sperm motility and the enzyme **hyaluronidase** released from the acrosome.
2.  **Penetration of the Zona Pellucida:**
    *   Binding of sperm to **ZP3 receptors** (ligands) on the zona pellucida.
    *   Release of **acrosin** (zona lysin) allows the sperm to penetrate this shell.
3.  **Fusion of Cell Membranes:**
    *   The plasma membranes of the sperm and oocyte fuse. The head and tail of the sperm enter the cytoplasm of the oocyte, but the plasma membrane is left behind.
4.  **Prevention of Polyspermy (Cortical Reaction):**
    *   As soon as the first sperm enters, the oocyte releases **cortical granules**.
    *   These granules alter the properties of the zona pellucida (Zona Reaction/Hardening), making it impermeable to other sperms.
5.  **Completion of Meiosis II:**
    *   The entry of the sperm stimulates the oocyte to finish the second meiotic division.
    *   This results in the formation of the **Mature Oocyte** and the extrusion of the **Second Polar Body**.
6.  **Formation of Pronuclei and Syngamy:**
    *   The male nucleus enlarges to form the **Male Pronucleus**.
    *   The female nucleus becomes the **Female Pronucleus**.
    *   The two pronuclei fuse (syngamy) to form a **Diploid Zygote** (46 chromosomes).

### Results of Fertilization
1.  **Restoration of Diploidy:** Returns chromosome number to 46 (23 from mother, 23 from father).
2.  **Sex Determination:**
    *   Sperm carrying X chromosome $\rightarrow$ Female (XX).
    *   Sperm carrying Y chromosome $\rightarrow$ Male (XY).
3.  **Initiation of Cleavage:** The metabolic activation of the egg triggers cell division.

### Post-Fertilization Events: Cleavage and Transport

Following fertilization (Day 0), the zygote undergoes rapid mitotic divisions (cleavage) as it travels down the fallopian tube toward the uterus.

| Time (Post-Fertilization) | Stage | Description | Key Features |
| :--- | :--- | :--- | :--- |
| **Day 1** | Two-cell stage | First cleavage completed. | |
| **Day 2-3** | Blastomeres | 4 to 8 cells. | Cells become smaller with each division. |
| **Day 4** | **[[Morula]]** | 16-cell stage (solid ball). | • Resembles a mulberry.<br>• **Enters the uterine cavity** on Day 4. |
| **Day 5** | **[[Blastocyst]]** | Fluid-filled cavity appears. | • **Inner cell mass (Embryoblast):** Forms the fetus.<br>• **Outer cell mass ([[Trophoblast]]):** Forms the placenta.<br>• Fluid cavity: Blastocoele. |
| **Day 5-6** | **Zona Hatching** | Shedding of zona pellucida. | Essential for implantation. |
| **Day 6-7** | **[[Implantation]]** | Blastocyst attaches to endometrium. | Usually in the fundus. |

> [!warning] Diagram Alert
> Flowchart of development from Zygote (Day 1) -> Morula (Day 4) -> Blastocyst (Day 5) -> Implantation (Day 7)

### Mnemonic for Fertilization Steps
**"C Z M"** (Like the country code)
*   **C**orona radiata penetration
*   **Z**ona pellucida penetration
*   **M**embrane fusion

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
