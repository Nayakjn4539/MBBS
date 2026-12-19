---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Viral Disease
up: 185
---

# Secondary Cell Strains

### Secondary Cell Strains (Diploid Cell Lines)

**Definition and Origin**
* **Secondary cell strains**, also commonly referred to as **diploid cell lines** or semi-continuous cell lines, are tissue cultures derived from the subculture of a primary cell culture. 
* *(Note: The detailed biological characteristics of secondary cell strains provided below are supplemented from medical knowledge outside the provided sources, as the sources solely classify them as one of the three types of cell lines alongside primary and continuous cell lines)*.

> [!warning] Diagram Alert
> flowchart illustrating the derivation of secondary cell strains from primary cell cultures and their limited division span leading to cellular senescence

**Key Characteristics**
* **Chromosome Number:** They retain the normal diploid chromosome number of the original host tissue.
* **Lifespan:** Unlike continuous (immortalized) cell lines, they have a limited lifespan and can only undergo a finite number of serial passages (typically 50 to 100 generations) before undergoing cellular senescence and dying.
* **Growth Pattern:** Upon incubation in a suitable **viral growth medium**, the cells adhere to the glass or plastic surface of the **tissue culture flasks** and divide to form a confluent **monolayer sheet** within a few days.
* **Safety Profile:** They are inherently free from latent animal viruses and lack oncogenic properties, which makes them highly advantageous for medical use.

**Common Examples**
* **WI-38**: A human embryonic lung fibroblast cell line.
* **MRC-5**: A human fetal lung fibroblast cell line.

> **Mnemonic to remember common secondary cell strains:**
> **M**y **W**onderful **L**ungs!
> * **M** = **MRC-5**
> * **W** = **WI-38**
> * **L**ungs = Both are **lung fibroblast cell lines**

**Clinical and Laboratory Applications**
* **Viral Isolation**: Secondary cell strains are highly susceptible to human viruses and are routinely used in the diagnostic laboratory for **viral culture**.
  * **Human fibroblasts** are considered the most ideal and specific cell lines for the isolation of **[[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]]** (CMV) from clinical specimens like throat washings and urine.
  * They are also utilized for the isolation of other challenging intracellular pathogens, such as the cultivation of *Rickettsiae* (using WI-38) and **Microsporidia** (using MRC-5).
* **Vaccine Production**: Because they are free from contaminating latent animal viruses (a risk associated with primary monkey kidney cells) and do not possess tumor-inducing potential (a risk associated with continuous carcinoma cell lines), they are the preferred substrate for manufacturing safe viral vaccines.
  * **[[Rabies Vaccine]]**: The **Human diploid cell vaccine** (HDC), a highly effective non-neural rabies vaccine, is prepared by propagating the **[[rabies virus]]** safely in human fetal lung fibroblast cell lines such as WI-38 and MRC-5.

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
