---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 744
---

# Squamous Metaplasia of Bladder

**Definition**
Squamous metaplasia of the [[urinary bladder]] is the reversible replacement of the native transitional epithelium (also known as urothelium) by stratified squamous epithelium. 

**Pathogenesis**
*   **Adaptive Response:** Under normal conditions, the urinary bladder is lined by specialized urothelium. In response to chronic irritation, trauma, or inflammation, the tissue undergoes a cellular adaptation (metaplasia) to form squamous epithelium. This newly formed epithelium is structurally more resilient and better equipped to withstand harsh physical, infectious, or chemical stressors.
*   **Malignant Transformation:** While initially a benign and reversible adaptive mechanism, long-standing squamous metaplasia carries a significant risk. Persistent irritation can lead to progressive genetic mutations, causing the tissue to undergo anaplasia and ultimately transforming into malignant neoplasia.

**Aetiology and Risk Factors**
The primary trigger is chronic irritation of the bladder mucosa. Common causes include:
*   **[[Schistosoma haematobium]] Infection:** A blood fluke (trematode) endemic to regions like Egypt and the Middle East. The parasite resides in the perivesical venous plexus and deposits calcified eggs into the bladder wall. This leads to intense chronic inflammation, extensive scarring, and prominent squamous metaplasia.
*   **[[Chronic cystitis]]:** Long-standing, persistent, or recurrent bacterial infections and inflammation of the urinary bladder.
*   **Urinary calculi (Bladder Stones):** Prolonged physical friction and mechanical trauma from stones present within the bladder or renal pelvis.

**Clinical Significance and Complications**
*   **[[Squamous Cell Carcinoma]] (SCC):** The most feared complication is the progression to squamous cell carcinoma of the urinary bladder. Because the normal bladder lacks squamous cells, essentially all cases of primary bladder SCC arise within a pre-existing background of squamous metaplasia.

> [!warning] Diagram Alert
> Flowchart illustrating the progression of normal urothelium responding to chronic irritation, developing into squamous metaplasia, and ultimately transforming into squamous cell carcinoma of the bladder

**Mnemonic** 
To easily remember the common triggers of Squamous Metaplasia in the bladder, remember **SSC** (which also conveniently stands for the complication it causes: **S**quamous **S**ell **C**arcinoma):
*   **S**tones (Urinary calculi)
*   **S**chistosomiasis (Schistosoma haematobium)
*   **C**hronic Cystitis

### Summary of Key Features

| Feature | Description |
| :--- | :--- |
| **Normal Histology** | Transitional epithelium (Urothelium) |
| **Metaplastic Histology** | Stratified squamous epithelium |
| **Key Pathogen** | Schistosoma haematobium |
| **Major Complication** | Squamous cell carcinoma |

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
