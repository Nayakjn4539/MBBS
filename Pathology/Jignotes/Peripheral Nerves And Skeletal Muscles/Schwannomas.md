---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1017
---

# Schwannomas

### Schwannoma (Neurilemmoma)

A schwannoma is a benign tumor that arises from [[Leprosy|Schwann cells]], which are the myelin-producing cells of the [[peripheral nervous system]]. It is one of the most common tumors of the peripheral nerves and typically follows an indolent, benign clinical course.

#### Clinical Features and Anatomic Location
*   **Common Sites:** Predominantly involves the cranial nerves or spinal nerves. Extradural sites are also common.
*   **Most Frequent Intracranial Location:** The cerebellopontine angle, specifically involving the vestibular branch of the 8th cranial nerve (vestibulocochlear nerve). 
*   **Symptoms:** Patients with 8th nerve involvement typically present with [[hearing loss]] and [[tinnitus]]. 

#### Genetics and Syndromic Associations
*   **Sporadic vs. Syndromic:** Most cases are sporadic and generally solitary.
*   **[[Neurofibromatosis Type 2]] (NF2):** The presence of bilateral schwannomas (especially bilateral acoustic neuromas) is a hallmark of NF2, an autosomal dominant disorder caused by a mutation on chromosome 22. 

#### Gross Pathology
*   **Appearance:** Firm, well-circumscribed, and encapsulated tumor mass.
*   **Cut Surface:** Tan and translucent, with occasional cystic spaces. 
*   **Nerve Relationship:** It characteristically produces an *eccentric enlargement* of the nerve root from which it arises. The native nerve fibers are usually found stretched over the tumor capsule and do not invade the tumor parenchyma.

#### Microscopic Pathology
Histologically, a schwannoma is composed of fibrocellular bundles that form a distinct whorled pattern, classically divided into two alternating microscopic zones:
*   **Antoni A area (Cellular):** Characterized by dense, compact cellularity. The tumor cells are spindle-shaped and often exhibit palisaded nuclei. These parallel arrays of palisading nuclei enclose anuclear eosinophilic zones, collectively forming diagnostic structures called **Verocay bodies**.
*   **Antoni B area (Hypocellular):** Characterized by loose, less cellular, and myxomatous areas.
*   **Secondary/Degenerative Changes:** Foci of degeneration frequently contain haemosiderin pigment and lipid-laden macrophages.

> [!warning] Diagram Alert
> Microscopic illustration comparing the dense, cellular Antoni A tissue with palisading nuclei (Verocay bodies) alongside the loose, hypocellular myxomatous Antoni B tissue.

#### Immunohistochemistry (IHC)
*   **[[Tumour Markers|S-100 protein]]:** Tumor cells characteristically strongly express S-100 protein, confirming their Schwann cell origin.

#### Differential Diagnosis: Schwannoma vs. Neurofibroma
It is critical to distinguish a schwannoma from a neurofibroma (another benign peripheral nerve sheath tumor), as their behavior, surgical management, and syndromic associations differ significantly.

| Feature | Schwannoma (Neurilemmoma) | Neurofibroma |
| :--- | :--- | :--- |
| **Number** | Generally solitary (unless associated with NF2) | Solitary or multiple (associated with NF1) |
| **Genetics** | Chromosome 22 disorder (Type 2 neurofibromatosis / NF2) | Chromosome 17 disorder (Type 1 neurofibromatosis / NF1) |
| **Gross Appearance** | Firm, encapsulated; cut surface tan and translucent | Soft, unencapsulated but well-demarcated; cut surface mucoid |
| **Microscopy** | Antoni A pattern with Verocay bodies and Antoni B pattern | Dense collagen fibres and abundant extracellular mucoid material |
| **Infiltration of Nerve** | Encapsulated along the edge; does not invade the nerve | May infiltrate the peripheral nerve fibers |
| **Immunohistochemistry** | Strongly positive for S-100 protein | Positive for Epithelial Membrane Antigen (EMA); sometimes S-100 |
| **Biological Behavior** | Invariably benign; extremely rare malignant transformation | May undergo malignant transformation to a malignant peripheral nerve sheath tumor (MPNST) |

#### Mnemonic
To easily remember the key features of Schwannoma, remember the **S's** and **2's**:
*   **S**chwann cells
*   **S**-100 protein positive
*   **S**ensorineural hearing loss (CN VIII involvement)
*   **S**pinal and cranial nerves
*   NF**2** (Type **2** neurofibromatosis)
*   Chromosome **22** 
*   **2** Histological patterns (Antoni A and Antoni B)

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
