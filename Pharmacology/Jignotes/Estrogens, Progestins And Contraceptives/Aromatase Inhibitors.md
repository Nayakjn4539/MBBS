---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 305
---

# Aromatase Inhibitors

#### Mechanism of Action
*   **Target Enzyme:** Aromatase inhibitors act by targeting and inhibiting the enzyme **aromatase**.
*   **Action:** In normal physiology, this enzyme is responsible for the peripheral conversion of [[androgens]] (such as testosterone and androstenedione) into **[[estrogens]]** (such as estradiol and estrone).
*   **Effect:** By blocking this crucial conversion step, these medications drastically reduce systemic **estrogen levels**. This deprives estrogen-dependent tissues (like certain types of breast tumors) of the growth-stimulating effects of the hormone.

> [!warning] Diagram Alert
> Flowchart showing Androgens being converted to Estrogen by the Aromatase enzyme, and the blockade of this step by Aromatase Inhibitors

#### Classification and Drugs
The most commonly prescribed agents in this class include:
*   **Letrozole** (Non-steroidal, reversible inhibitor)
*   **Anastrozole** (Non-steroidal, reversible inhibitor)
*   **Exemestane** (Steroidal, irreversible inhibitor/inactivator)

> **Mnemonic:** Remember the aromatase inhibitors using the acronym **"ALE"**: **A**nastrozole, **L**etrozole, **E**xemestane.

#### Therapeutic Uses
*   **[[Breast Cancer]]:** Aromatase inhibitors are primarily indicated for the treatment of **estrogen receptor-positive breast cancer**. 
    *   *Treatment Selection Guide:* In premenopausal women, Tamoxifen (a Selective Estrogen Receptor Modulator) is typically the drug of choice. However, in **post-menopausal women**, Aromatase inhibitors (Letrozole, Anastrozole, Exemestane) are the preferred agents.

#### Adverse Effects
The adverse effects of these drugs are primarily a direct result of severe estrogen depletion in the body. Common side effects include:
*   **Vasomotor symptoms:** Hot flushes and night sweats.
*   **Musculoskeletal effects:** Joint pain (**arthralgia**), muscle aches, and a significantly increased risk of **[[osteoporosis]]** and bone fractures (because estrogen normally has a protective effect on bone mineral density).
*   **General symptoms:** Fatigue, weakness, and vaginal dryness.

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
