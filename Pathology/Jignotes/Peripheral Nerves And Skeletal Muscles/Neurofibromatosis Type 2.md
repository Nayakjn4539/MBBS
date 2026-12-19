---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1020
---


# Neurofibromatosis Type 2 (NF2)

### Basic Concept and Genetics
Neurofibromatosis type 2 is an inherited genetic disorder that predisposes individuals to the development of multiple tumors of the [[central nervous system]] and [[peripheral nervous system]]. 
* **Inheritance Pattern**: It follows an autosomal dominant inheritance pattern.
* **Genetic Mutation**: The disease is caused by a mutation or deletion involving chromosome 22 (specifically the NF2 gene located at the 22q12 band). 

> **Mnemonic:** 
> **NF2** Rule of **2**s: 
> Affects chromosome **22** 
> Causes **2** (bilateral) acoustic neuromas
> Type **2** neurofibromatosis

> [!warning] Diagram Alert
> flowchart showing the genetic mutation of NF2 gene on chromosome 22 leading to the development of bilateral schwannomas, meningiomas, and ependymomas

### Associated Neoplasms
The hallmark of Neurofibromatosis type 2 is the development of specific nervous system tumors:

#### 1. Bilateral Schwannomas (Acoustic Neuromas)
The most characteristic and defining lesions in NF2 are bilateral [[schwannomas]] (also known as neurilemmomas).
* **Location**: They classically involve the vestibulocochlear nerve (cranial nerve VIII) at the cerebellopontine angle.
* **Clinical Features**: Patients typically present with progressive [[hearing loss]] and [[tinnitus]] due to the compression of the cranial nerve by the tumor.
* **Microscopic Morphology**: 
  * The tumors are well-encapsulated and composed of [[Leprosy|Schwann cells]] expressing the [[Tumour Markers|S-100 protein]].
  * Display a biphasic architectural pattern consisting of dense, compact cellular areas called **Antoni A areas** and loose, myxomatous hypocellular areas called **Antoni B areas**.
  * Characteristic nuclear palisading forms structures known as **Verocay bodies** within the Antoni A regions.

#### 2. Meningiomas
Patients with NF2 have a markedly increased risk of developing [[meningiomas]], which are often multiple.
* **Genetics in Meningioma**: The loss of chromosome 22 and deletions in the 22q12 region harboring the NF2 gene are the most common genetic abnormalities found in these tumors.
* **Gross & Microscopic Pathology**: These tumors arise from arachnoid cap cells of the meninges, grow as well-demarcated masses attached to the dura mater, and microscopically display a whorled pattern of cells often containing calcified concentric structures called **psammoma bodies**.

#### 3. Ependymomas
* **Site and Association**: There is a documented association between NF2 gene mutations and the development of spinal ependymomas (tumors arising from the ependymal lining of the ventricular system and spinal canal).
* **Microscopy**: Characterized by the formation of **perivascular pseudorosettes** (tumor cells arranged around blood vessels). 

### Comparison: Neurofibromatosis Type 1 vs. Type 2

| Feature | [[Neurofibromatosis Type 1]] (NF1) | Neurofibromatosis Type 2 (NF2) |
| :--- | :--- | :--- |
| **Genetics/Chromosome** | Chromosome 17 disorder | Chromosome 22 disorder |
| **Inheritance** | Autosomal dominant inheritance | Autosomal dominant inheritance |
| **Hallmark Tumors** | Multiple cutaneous [[neurofibromas]], plexiform neurofibromas, optic nerve gliomas | Bilateral schwannomas (acoustic neuromas), meningiomas, ependymomas |
| **Characteristic Clinical Signs** | Multiple pigmented cafe au lait spots, [[Neurocutaneous Syndromes\|Lisch nodules]] (pigmented iris hamartomas) | Hearing loss, tinnitus, neurological deficits from CNS masses |
| **Tumor Behavior** | Neurofibromas may undergo malignant transformation into malignant peripheral nerve sheath tumors (MPNST) | Schwannomas are almost invariably benign and rarely undergo malignant transformation |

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
