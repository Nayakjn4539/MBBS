---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 501
---

# Polyamines

### Overview of Polyamines

Polyamines are aliphatic biological amines that contain multiple amino groups. They are positively charged at physiological pH, which allows them to easily associate with negatively charged intracellular molecules like nuclear [[DNA]] and RNA. 

**Key Examples of Polyamines:**
*   **[[Putrescine]]**: Formed via decarboxylation of Ornithine.
*   **[[Spermidine]]**: Derived from Putrescine and [[Methionine]].
*   **[[Spermine]]**: Derived from Spermidine and Methionine.
*   **Cadaverine**: Formed via decarboxylation of [[Lysine]].

***

### Biosynthesis of Polyamines

The primary precursors for the synthesis of polyamines are **Ornithine** and **S-adenosyl methionine** (SAM). 

> [!warning] Diagram Alert
> Flowchart showing the synthesis of polyamines from ornithine and SAM, including the sequential formation of putrescine, spermidine, and spermine

#### Step-by-Step Biosynthetic Pathway:
1.  **Formation of Putrescine:** Ornithine undergoes decarboxylation catalyzed by **Ornithine decarboxylase (ODC)** to form Putrescine.
    *   *Key properties of ODC:* It is the rate-limiting enzyme, requires **Pyridoxal phosphate (PLP)** as a coenzyme, and is highly inducible by [[steroid hormones]]. 
2.  **Activation of SAM:** S-adenosyl methionine is decarboxylated by *SAM decarboxylase*. 
    *   *Note:* In mammals, SAM decarboxylase is unique because it utilizes [[pyruvate]] as a covalently bound prosthetic group rather than PLP.
3.  **Formation of Spermidine:** Decarboxylated SAM acts as an aminopropyl donor. It donates 3 carbon atoms and 1 alpha-amino group to Putrescine to form **Spermidine**.
4.  **Formation of Spermine:** A second molecule of decarboxylated SAM donates another aminopropyl group to Spermidine, resulting in the formation of **Spermine**.

> **Mnemonic for Polyamine Synthesis Order:**
> **O**ur **P**rofessor **S**tudies **S**perm
> **O**rnithine âž” **P**utrescine âž” **S**permidine âž” **S**permine

***

### Biological Functions of Polyamines

Because they bear multiple positive charges, polyamines strongly interact with polyanions like DNA, RNA, and [[phospholipids]].

| Function Category | Description of Role |
| :--- | :--- |
| **Genetic Regulation** | Involved in the regulation of transcription and translation. They facilitate DNA packaging and stabilize [[nucleic acids]]. |
| **Cellular Growth** | Act as essential growth factors. They play a critical role in cellular proliferation and differentiation. |
| **Reproduction** | Present in extremely high concentrations in semen (synthesized by the [[prostate gland]]). |
| **Neuromodulation** | Function within the [[central nervous system]] (concentration in the brain is approximately 2 mM). |

***

### Degradation of Polyamines

The catabolism of polyamines is essentially the reverse of their synthesis but utilizes oxidative enzymes:
1.  **Spermine** is oxidized by *polyamine oxidase* back into Spermidine.
2.  **Spermidine** is further oxidized by the same enzyme into Putrescine.
    *   *During these steps, the "di-amino propane" moieties are released and converted to Î²-amino propionaldehyde.*
3.  **Putrescine** is ultimately oxidized by *diamine oxidase* into [[ammonia]] ($NH_4^+$) and carbon dioxide ($CO_2$).

***

### Clinical Significance and Tumor Markers

#### Polyamines as Tumor Markers
Because of their direct involvement in cell division and growth, the excretion of polyamines is highly elevated in patients with malignant cancers. 
*   **Putrescine**: Best marker for **cell proliferation** (tumor growth).
*   **Spermidine**: Best marker for **tumor cell destruction** (response to therapy/cell death).

#### Pharmacological Inhibition: DFMO
**[[Difluoromethyl ornithine]] (DFMO)**, also known as Eflornithine, is a powerful, irreversible *suicide inhibitor* of Ornithine decarboxylase (ODC). 

**Therapeutic Applications of DFMO:**
1.  **[[Trypanosomiasis-African Sleeping Sickness|African sleeping sickness]] and [[Leishmaniasis\|Kala-azar]]:** 
    *   *Mechanism:* The parasites (e.g., *Trypanosomes*) have a very slow turnover rate (long half-life) for ODC. In contrast, the half-life of human ODC is extremely short (only 5 minutes). DFMO permanently inactivates ODC. Humans rapidly synthesize new ODC enzymes to replace the inhibited ones, but the parasites cannot, leading to an inability of the parasite to divide and subsequent death by the host's immune system.
2.  **Pneumocystis carinii Infection:** Effectively used against this opportunistic parasite, commonly seen in [[AIDS]] patients.
3.  **Topical Depilatory Agent:** DFMO is an effective hair growth-inhibiting agent. It is utilized topically to retard unwanted facial hair growth, particularly in postmenopausal women.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
