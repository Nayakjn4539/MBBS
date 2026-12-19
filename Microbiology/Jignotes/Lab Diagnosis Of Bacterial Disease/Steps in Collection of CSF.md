---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Bacterial Disease
up: 83
---

# Steps in Collection of CSF

### Steps in Collection of [[Cerebrospinal Fluid]] (CSF)

The collection and proper handling of cerebrospinal fluid (CSF) is a critical, time-sensitive procedure in the diagnosis of bacterial meningitis and other central nervous system infections.

#### 1. Method of Collection
*   **Procedure:** Organization Of Nervous System is primarily obtained via a [[lumbar puncture]] (spinal tap).
*   **Sterility:** The procedure must be performed under strict aseptic conditions to prevent the introduction of skin flora into the subarachnoid space and to avoid contaminating the specimen. 

#### 2. Specimen Partitioning
The extracted CSF volume is typically distributed into three separate sterile containers or tubes. This ensures that different laboratory departments can process the fluid simultaneously without risk of cross-contamination.

| Tube Number | Laboratory Department | Purpose / Analysis |
| :--- | :--- | :--- |
| **Tube 1** | Hematology / Pathology | Cell count and leukocyte differential. |
| **Tube 2** | Clinical Chemistry | Biochemical analysis (specifically measuring glucose concentration and protein levels). |
| **Tube 3** | Microbiology | Bacteriological examination, including [[Staining techniques - Gram staining#Gram Staining\|Gram staining]], [[Streptococcus pyogenes#Antigen Detection\|antigen detection]], and bacterial culture. |

*Mnemonic for CSF Tubes:* **C-B-B**
*   **C**ell count (Tube 1)
*   **B**iochemical analysis (Tube 2)
*   **B**ugs / Bacteriological examination (Tube 3)

#### 3. Transport and Storage Rules
*   **Immediate Processing:** As CSF is a highly precious and sterile specimen, it must be transported to the microbiology laboratory and processed *immediately* without any delay.
*   **Temperature Restrictions:**
    *   **DO NOT REFRIGERATE:** CSF specimens must *never* be refrigerated. Cold temperatures will readily kill fastidious agents of pyogenic meningitis, such as *[[Neisseria meningitidis]]* (meningococcus) and *[[Haemophilus influenzae]]*.
    *   **Incubation:** If a delay in processing is expected, the specimen must be kept at room temperature or placed in a bacteriological incubator at 37°C.

#### 4. Initial Laboratory Processing
Because the bacterial load in CSF can be relatively low (sometimes requiring greater than 10⁴ organisms/mL to be visible on a direct smear), the fluid must be prepared to maximize the yield of the pathogen.
*   **Centrifugation:** The sample is centrifuged (e.g., using a cytospin) to concentrate the pathogens into a pellet.
*   **Supernatant:** The clear fluid on top is drawn off and used for capsular antigen detection (via latex agglutination test) and further biochemical analysis.
*   **Sediment:** The concentrated pellet is used to prepare smears for [[direct microscopy]] (like Gram staining, Ziehl-Neelsen staining for *[[Mycobacterium tuberculosis]]*, or India ink preparation for *[[Cryptococcus neoformans]]*) and to inoculate enriched culture media (such as chocolate agar and blood agar).

> [!warning] Diagram Alert
> Flowchart illustrating the steps of CSF collection via lumbar puncture, partitioning into three sterile tubes, and subsequent transport and centrifugation at 37°C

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
