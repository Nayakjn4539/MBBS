---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 852
---


# Lactotroph Adenoma (Prolactinoma)

A lactotroph adenoma, most commonly referred to as a prolactinoma, is a benign tumor of the anterior pituitary gland characterized by the abnormal secretion of the hormone [[prolactin]]. 

### Epidemiology and Significance
* It is the single most common type of functional (hormone-producing) [[pituitary adenoma]] in clinical practice.

### Clinical Manifestations
The clinical features of a lactotroph adenoma depend significantly on the patient's biological sex and the physical size of the tumor. Symptoms arise either from the systemic effects of excess prolactin or from the local structural compression caused by an expanding tumor mass.

**1. Hormonal Effects (Hyperprolactinemia)**
* *Females:* Classically present with galactorrhea (inappropriate milk production and secretion) and [[amenorrhea]] (absence of menstrual periods).
* *Males:* Most frequently present with a decreased libido and headache. 

**2. Mass Effects (Local Compression)**
As the pituitary adenoma enlarges, it can encroach upon surrounding structures, leading to the following complications:
* **Visual Disturbances:** Upward expansion of the tumor compresses the [[optic chiasm]], classically resulting in [[Optic Chiasm#Bitemporal Hemianopsia|bitemporal hemianopsia]] (loss of the outer visual fields).
* **[[Hypopituitarism]]:** Expanding tumor mass can compress the adjacent normal pituitary tissue, leading to a generalized decrease in the secretion of other essential pituitary hormones.
* **Neurological Symptoms:** The mass effect within the confined bony space of the sella turcica frequently causes headache.

#### Table: Clinical Presentation based on Gender and Tumor Size
| Presentation Category | Classic Signs and Symptoms |
| :--- | :--- |
| **Female Patients** | Galactorrhea, Amenorrhea |
| **Male Patients** | Decreased libido, Headache |
| **Mass Effects (Macroadenomas)** | Bitemporal hemianopsia, Hypopituitarism, Headache |

> [!warning] Diagram Alert
> anatomical illustration of the anterior pituitary gland showing a lactotroph adenoma expanding upwards to compress the optic chiasm, accompanied by a visual field map demonstrating bitemporal hemianopsia

### Pathology and Microscopic Features
* **Cell of Origin:** Derived from the prolactin-secreting cells (lactotrophs) of the anterior pituitary gland.
* **Microscopic Findings:** Histological evaluation may reveal the presence of psammoma bodies within the prolactinoma. These are concentric laminations formed by progressive foci of dystrophic calcification.

### Treatment and Management
Unlike many other solid tumors, the primary treatment for a lactotroph adenoma is medical rather than surgical.

* **Pharmacological Therapy:** The cornerstone of management involves the use of dopamine agonists.
  * *Examples:* [[Bromocriptine]] and cabergoline.
  * *Mechanism:* These agents mimic the natural inhibitory effect of dopamine on lactotrophs, which serves to strongly suppress prolactin production and successfully shrinks the tumor.
* **Surgical Intervention:** Surgical resection is generally reserved only for larger lesions that fail to respond to medical therapy or when there are severe, progressive compressive symptoms.

### Mnemonic
To easily recall the core features of this condition, use the mnemonic **"MILK"**:
* **M**ost common functional pituitary adenoma
* **I**nhibited by dopamine agonists (e.g., cabergoline, bromocriptine)
* **L**oss of libido (in males) and loss of menses (amenorrhea in females)
* **K**hiasm compression (causes bitemporal hemianopsia)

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
