---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Olfaction
up: 1485
---

# Odorant Binding Proteins

### Role of Mucus and Odorant-Binding Proteins in Olfaction

The detection of smell relies on the successful transport of odoriferous substances (odorants) to the olfactory receptors located on the cilia of the [[olfactory receptor cells]]. The [[olfactory epithelium]] is covered by a layer of water-soluble mucus, which plays a critical role in this process.

#### Mechanism of Odorant Transport
For an odorant to trigger a sensory response, it must first dissolve in the mucus layer and make contact with the olfactory receptors. Odorants are generally small molecules with few carbon atoms, but they differ in their solubility:

*   **Water-Soluble Odorants:** These molecules can easily and directly dissolve into the hydrophilic mucus overlying the olfactory epithelium to reach the receptor sites on the cilia.
*   **Lipid-Soluble Odorants:** Because the mucus layer is hydrophilic, lipid-soluble odorants cannot dissolve or travel through it on their own. To overcome this barrier, they must bind to a specialized carrier known as an **Odorant-Binding protein**. The Odorant-Binding protein encapsulates the lipid-soluble odorant, making it soluble enough to be transported through the mucus and successfully delivered to the olfactory receptors.

#### Source of Odorant-Binding Proteins
*   Odorant-Binding protein is synthesized and secreted directly into the nasal mucus by the **lateral nasal gland**.

> [!warning] Diagram Alert
> A flowchart showing the distinct pathways of water-soluble and lipid-soluble odorants traveling through the nasal mucus to reach the olfactory receptors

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
