---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 502
---
# Putrescine

**Definition and Classification**
*   Putrescine is a volatile [[biogenic amine]] (specifically a diamine) that belongs to the group of ubiquitous [[polyamines]].
*   It is naturally produced in both mammalian and bacterial cells and is historically associated with the foul odor of tissue putrefaction in the intestines.
*   In human metabolism, it serves as a critical intermediate in aliphatic acid metabolism and amino acid catabolism.

**Biosynthesis Pathway**
*   **Precursor:** Ornithine (a non-proteinogenic amino acid and key intermediate of the [[Urea Cycle|urea cycle]]).
*   **Enzyme:** **Ornithine decarboxylase (ODC)**. This enzyme catalyzes the **rate-limiting step** of polyamine synthesis.
*   **Coenzyme Required:** Pyridoxal phosphate (PLP / Vitamin B6). 
*   **Reaction:** 
    *   Ornithine $\xrightarrow{Ornithine\ decarboxylase\ +\ PLP}$ Putrescine + $CO_2$

**Physiological Role and Derivatives**
*   The primary metabolic role of putrescine is to serve as the foundational precursor for the synthesis of higher, biologically active polyamines:
    1.  **[[Spermidine]]**
    2.  **[[Spermine]]**
*   **Mechanism of Conversion:** The synthesis of spermidine and spermine from putrescine requires the addition of propylamine groups. These groups are donated by decarboxylated **[[S-adenosylmethionine]]** (Active Methionine).
*   **Function of Polyamines:** The derivatives of putrescine are essential for cell growth, cell proliferation, and the stabilization of highly negatively charged molecules like [[nucleic acids]] (DNA and RNA) and cellular membranes.

> [!warning] Diagram Alert
> Flowchart illustrating the synthesis of Putrescine from Ornithine via Ornithine decarboxylase, and its subsequent step-wise conversion to Spermidine and Spermine utilizing S-adenosylmethionine

**Catabolism and Degradation**
*   The polyamine pathway is partially reversible; higher polyamines like spermidine can undergo oxidation by specific oxidases to reform putrescine.
*   Ultimately, putrescine is oxidized by diamine oxidases to yield ammonium ions ($NH_4^+$) and $CO_2$, which are then safely cleared by the body.

**Key Characteristics Summary**

| Feature | Description |
| :--- | :--- |
| **Source Amino Acid** | Ornithine |
| **Rate-Limiting Enzyme** | Ornithine decarboxylase |
| **Essential Coenzyme** | Pyridoxal phosphate (PLP) |
| **Higher Polyamine Derivatives** | Spermidine, Spermine |
| **Required for Derivatives Synthesis** | S-adenosylmethionine (SAM) |
| **Final Degradation Products** | Ammonium ion ($NH_4^+$) and $CO_2$ |

*Mnemonic to remember the sequence of Polyamine Synthesis:*
***"Ordinarily, Putrid Sperm Smells"***
*   **Or**dinarily = Ornithine (Precursor)
*   **Putrid** = Putrescine (1st Polyamine)
*   **Sperm** = Spermidine (2nd Polyamine)
*   **Smells** = Spermine (3rd Polyamine)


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
