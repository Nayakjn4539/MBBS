---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 724
---

# Medullary Sponge Kidneys

### Medullary Sponge Kidney

**Overview and Pathogenesis**
*   Medullary sponge kidney is a relatively common and generally innocuous form of cystic disease of the renal medulla. 
*   It is characterized by multiple cystic dilatations of the papillary ducts located strictly within the medulla.
*   **Inheritance Pattern:** It is inherited via autosomal dominant transmission.

**Clinical Features**
*   **Onset:** Typically manifests in adults.
*   **Asymptomatic Presentation:** Frequently recognized merely as an incidental radiographic finding.
*   **Symptomatic Presentation:** When clinically apparent, patients may complain of:
    *   Colicky flank pain
    *   Dysuria
    *   [[Haematuria]]
    *   Passage of sandy material in the urine
*   **Renal function:** Remains largely normal in most patients. Mild impairment may occur in long-standing disease secondary to complications such as superimposed infections and calculus formation.

**Morphologic Features**

> [!warning] Diagram Alert
> gross cross-section of kidney showing multiple small cystic dilatations restricted to the medullary pyramids with small spherical calculi and a normal cyst-free cortex

*Gross Appearance*
*   **Kidney Size:** May be enlarged, normal, or shrunken (size variation depends primarily on the extent of secondary pyelonephritis).
*   **Cut Surface:** The characteristic defining feature is the presence of several small (measuring less than 0.5 cm in diameter) cystically dilated papillary ducts.
*   **Calculi:** The cystic spaces frequently contain spherical calculi.
*   **Cortex:** The renal cortex is completely spared from cyst formation.

*Microscopic Features*
*   **Cyst Lining:** The cysts are lined by a highly variable epithelium, which may appear as:
    *   Tall columnar epithelium
    *   Cuboidal epithelium
    *   Transitional epithelium
    *   Squamous epithelium
*   **Cortical Changes:** Cortical cysts are *never* a component of this condition, though the cortex may show evidence of secondary pyelonephritis.

**Mnemonic to Remember Medullary Sponge Kidney**
Use the word **SPONGE** for quick exam recall:
*   **S**andy material passed in urine
*   **P**apillary ducts (site of the characteristic cystic dilatations)
*   **O**ften asymptomatic (typically an incidental radiographic finding)
*   **N**ormal renal function (unless complicated)
*   **G**enetics: Autosomal dominant transmission
*   **E**pithelium of cysts is highly variable (columnar, cuboidal, transitional, or squamous)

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
