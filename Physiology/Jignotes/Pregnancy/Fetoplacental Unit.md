---
status: pending
tags: []
subject: Physiology
topic: Pregnancy
up: 1067
---

# Fetoplacental Unit

### Definition and Overview
The [[Human Chorionic Gonadotropin|fetus]] and the placenta interact synergistically in the formation of [[steroid hormones]] beginning by the 12th week of intrauterine life. This functional and highly coordinated collaboration is termed the fetoplacental unit. 

The primary function of this unit is [[steroidogenesis]], ensuring the maintenance of pregnancy and the proper development of the fetus. Neither the placenta nor the fetus contains all the necessary enzymes to synthesize vital steroid hormones independently; they must share precursors to complete the metabolic pathways.

> [!warning] Diagram Alert
> flowchart showing the interaction and transport of steroid precursors between mother's blood, placenta, and fetus for the synthesis of progesterone, cortisol, estradiol, and estriol

### Steps in Fetoplacental Steroidogenesis
The synthesis of hormones in the fetoplacental unit requires strict compartmentalization of steps across the mother, the placenta, and the fetus.

**1. Maternal Contribution:**
*   The mother's blood supplies the initial substrate, maternal cholesterol, to the placenta.

**2. Placental Contribution (Initial Phase):**
*   The placenta takes up the cholesterol and synthesizes pregnenolone and [[progesterone]].
*   The placenta lacks the necessary 17α-hydroxylase and 16α-hydroxylase enzymes, so it cannot independently convert these precursors into [[androgens]] or [[estrogens]]. Therefore, it exports them to the fetus.

**3. Fetal Contribution:**
*   **Progesterone Utilization:** Some of the progesterone enters the [[fetal circulation]] and travels to the fetal adrenal glands, where it provides the substrate for the formation of [[cortisol]] and corticosterone.
*   **Pregnenolone Utilization:** Some of the pregnenolone enters the fetus and combines with endogenously synthesized pregnenolone in the fetal liver. 
*   In the fetal adrenal glands, these substrates are converted into the androgen precursors dehydroepiandrosterone sulfate (DHEAS) and 16-hydroxydehydroepiandrosterone sulfate (16-OHDHEAS).
*   *Note:* The critical step of **16-hydroxylation** occurs strictly within the fetal adrenal glands and the fetal liver.

**4. Placental Contribution (Final Phase):**
*   The newly formed DHEAS and 16-OHDHEAS are transported back from the fetus to the placenta.
*   The placenta (which contains high levels of sulfatase and aromatase enzymes) converts DHEAS into [[Cholesterol to steroid hormones|estradiol]].
*   The placenta converts 16-OHDHEAS into estriol.
*   These finished estrogens are then released into the maternal bloodstream.

### Compartmentalization of Steroidogenesis

| Compartment | Source / Substrate Provided | Main End Product Synthesized |
| :--- | :--- | :--- |
| **Maternal Blood** | [[Cholesterol]] | N/A (Provides raw material) |
| **Placenta** | Cholesterol (from mother), DHEAS, 16-OHDHEAS (from fetus) | Pregnenolone, Progesterone, Estradiol, Estriol |
| **Fetal Liver & Adrenals** | Pregnenolone, Progesterone (from placenta) | Cortisol, Corticosterone, DHEAS, 16-OHDHEAS |

### Clinical Application
*   **Marker of Fetal Well-being:** The principal estrogen formed during pregnancy is estriol. Because fetal 16-OHDHEAS is the absolute requisite substrate for the placenta to synthesize estriol, the level of estriol is highly dependent on a functioning fetal liver and adrenal gland. 
*   Consequently, measuring maternal urinary estriol excretion is used clinically as a reliable index to monitor the state of the fetus and overall fetal well-being.

### Mnemonic
To easily remember the sequence of sharing in the fetoplacental unit, use the mnemonic **"Call Papa And Eat"**:
*   **C** = **Cholesterol** (Mother gives this to Placenta)
*   **P** = **Progesterone** / **Pregnenolone** (Placenta makes these and gives to Fetus)
*   **A** = **Androgens** like DHEAS & 16-OHDHEAS (Fetus makes these and gives back to Placenta)
*   **E** = **Estrogens** like Estriol (Placenta finishes the job and releases them)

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
