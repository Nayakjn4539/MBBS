---
status: pending
tags: []
subject: Physiology
topic: Cell Reproduction
up: 40
---

### Genetic Mutations and Cancer

Cancer is a disease of unregulated cell reproduction and proliferation driven by alterations in the cellular genome. Normally, the [[cell cycle]] is highly controlled to prevent runaway replication. However, specific mutations in the [[DNA]] can cause ordinary cells to bypass these regulatory checkpoints, leading to the formation of malignant tumors. 

#### Basic Mechanisms of Malignant Transformation
For a normal cell to transform into a [[Molecualr Basis of Cancer|cancer cell]], key regulatory mechanisms must be altered. 
*   **Abnormal Protein Synthesis:** Gene mutations alter the base sequence in the DNA, which leads to the transcription and translation of abnormal [[Protein|proteins]] that fail to properly regulate the cell cycle.
*   **Role of [[Telomerase]]:** Normally, [[chromosomes]] are capped by [[Telomere\|telomeres]] that shorten with each cell division, acting as a biological clock that eventually halts replication. In cancer cells, the enzyme telomerase is inappropriately activated. This maintains [[telomere]] length, allowing the cell to bypass natural senescence and replicate uncontrollably.

> [!warning] Diagram Alert
> Diagram showing the structure of a chromosome with telomeres at the ends, contrasting the shortening of telomeres in normal nonreplicating cells versus the maintenance of telomere length by telomerase in cancerous cells

#### Proto-oncogenes vs. [[Oncogenes]]
The transition to malignancy heavily involves genes that control cellular growth and division.
*   **Proto-oncogenes:** These are normal, healthy genes that govern physiological cell growth, division, and differentiation.
*   **Oncogenes:** These are the mutated, abnormal versions of proto-oncogenes. They are responsible for producing the malignant properties of a cell by driving continuous, unregulated cellular proliferation. Over 100 distinct oncogenes have been identified in the genomes of various cancer cells.

#### [[Tumor Suppressor Genes]] (Anti-oncogenes)
While oncogenes act as the "gas pedal" for cell division, tumor suppressor genes act as the "brakes". They produce proteins that normally suppress tumors and prevent unchecked growth. Over 10 major tumor suppressor genes have been described.

**The p53 Gene and Protein**
The most clinically significant and extensively studied tumor suppressor gene is the **p53 gene**, located on **human chromosome 17**. 
*   **Normal Function:** The [[p53 protein]] acts as a nuclear transcription factor. When DNA damage occurs, it increases the production of a **21-kDa protein** that blocks cell cycle enzymes. This pauses the cell cycle, permitting time for DNA repair. If the damage is too severe, the p53 protein triggers **[[apoptosis]]** (programmed cell death).
*   **Pathology:** The p53 gene is mutated in up to 50% of all human cancers. Without functional p53 protein, the cell cannot pause the cell cycle to repair DNA. Consequently, mutant cells survive, accumulate further mutations, and become cancerous.

#### Why Every Mutation Doesn't Lead to Cancer
Despite frequent genetic mutations occurring in the body, full-blown cancer is relatively rare because of several protective barriers:
1.  **Lack of Survival Advantage:** Most mutated cells do not possess a growth or survival advantage over normal cells and simply die off.
2.  **Destruction by the Immune System:** Abnormal proteins produced by mutated genes activate the body's immune system. [[Antibodies]] and sensitized lymphocytes quickly target and destroy these anomalous cells. 
    *   *Clinical Note:* Patients undergoing **[[immunosuppression]]** (e.g., following organ transplantation) have up to a 5-fold increased risk of developing cancer because this immune surveillance is compromised.
3.  **Requirement of Multiple Mutations:** A single mutation is rarely sufficient. Malignancy usually requires the *simultaneous* presence of several different activated oncogenes (e.g., one to drive rapid reproduction and another to induce [[angiogenesis]] to supply blood to the tumor).
4.  **Hereditary Predisposition:** Individuals who inherit a genome already containing one or more mutated oncogenes require fewer subsequent somatic mutations to develop cancer, making them much more susceptible.

#### Viral Causes of Cancer (Oncoviruses)
Certain viruses can directly induce mutations that lead to cancer by integrating their genetic material into the host's genome. 

| Viral Mechanism | Description | Examples of Human Oncoviruses |
| :--- | :--- | :--- |
| **DNA Viruses** | The viral DNA strand inserts itself directly into one of the host chromosomes, causing a mutation that disrupts normal cell cycle control. | [[Human papilloma virus]] (HPV), Hepatitis B virus, [[Epstein-Barr virus]], Merkel cell polyomavirus, Kaposi sarcoma-associated herpes virus (KSHV) |
| **RNA Viruses** | The virus uses **[[reverse transcriptase]]** to transcribe its RNA into DNA. This new DNA then inserts into the host cell genome, leading to malignant transformation. | [[Human immunodeficiency virus]] (HIV), [[Hepatitis C\|Hepatitis C virus]], Human T-cell leukemia virus |

> **Mnemonic for major Oncoviruses:** 
> **H**e **H**as **E**xtra **H**igh **P**otential (for) **C**ancer!
> **H**PV, **H**epatitis B/C, **E**pstein-Barr, **H**IV, **P**olyomavirus, **C**ancer.

#### Therapeutic Applications
Advances in molecular genetics have paved the way for novel treatments:
*   **[[Gene therapy and application of genetics in medicine|Gene Therapy]]:** An oncogenic gene can be targeted and inactivated by introducing a functional copy of a tumor suppressor gene (such as the normal p53 gene) directly into the tumor, which can selectively kill the cancer cells or restore normal apoptosis.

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
