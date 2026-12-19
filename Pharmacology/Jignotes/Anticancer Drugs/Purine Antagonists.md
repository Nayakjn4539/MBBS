---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1258
---

# Purine Antagonists

### Purine Antagonists in Cancer Chemotherapy

Purine antagonists are a critical subclass of [[antimetabolites]] utilized extensively in cancer chemotherapy and [[immunosuppression]]. They function by mimicking naturally occurring purines, thereby subverting essential cellular processes required for the survival and proliferation of malignant cells.

#### Mechanism of Action
*   **Targeting DNA and RNA Synthesis:** These agents are directed against metabolic sites essential to cell replication by restricting the availability of purines required for the synthesis of DNA and RNA.
*   **Cell-Cycle Specificity:** Because they interfere directly with [[DNA Replication|DNA synthesis]], purine antagonists are most effective during the [[Cell Cycle\|S phase]] (DNA synthetic phase) of the cell cycle. 
*   **Enzymatic Inhibition:** They actively inhibit the *de novo* synthesis of the purine ring and block critical nucleotide interconversions.
*   **Cytotoxicity:** By disrupting these pathways, they cause a lethal cytotoxic event or [[apoptosis]] in actively dividing cells.

> [!warning] Diagram Alert
> flowchart showing the cell cycle highlighting the S-phase, the de novo purine synthesis pathway, and the specific enzymatic steps blocked by purine antagonists

#### Key Purine Antagonists

| Drug | Key Indications | Pharmacological Notes & Unique Features |
| :--- | :--- | :--- |
| **[[6-Mercaptopurine]] (6-MP)** | [[Acute lymphoblastic leukemia]] (maintenance of remission), [[Crohn disease]] | Thiol analog of hypoxanthine; one of the first purine analogs proven beneficial for neoplastic disease. |
| **[[Azathioprine]]** | Crohn disease, prophylaxis of [[organ transplant rejection]] | Acts as a prodrug; it exerts its cytotoxic and immunosuppressive effects only after being converted to 6-Mercaptopurine. |
| **[[6-Thioguanine]] (6-TG)** | [[Acute myeloid leukemia]] (AML), various hematological malignancies | Works similarly to 6-MP by inhibiting purine ring biosynthesis and nucleotide interconversions. |
| **Cladribine** | [[Hairy cell leukemia]] (Drug of Choice), Relapsing-remitting multiple sclerosis, Secondary progressive multiple sclerosis | Selectively depletes [[B cells]]; requires strict monitoring due to severe boxed warnings. |
| **[[Fludarabine]]** | [[Chronic lymphocytic leukemia]] (CLL) | Major component of the FCR regimen (Fludarabine, Cyclophosphamide, Rituximab) for indolent B-cell malignancies. |

#### Pharmacogenetics and Metabolism 
The metabolic breakdown and clearance of thiopurines (such as 6-Mercaptopurine and Azathioprine) are highly dependent on specific host enzymes, making [[Irinotecan#Pharmacogenomics|pharmacogenomics]] a critical part of safe prescribing:
*   **Thiopurine methyltransferase (TPMT):** Genetic variants in the *TPMT* gene mediate severe thiopurine-related bone marrow suppression. Patients with slow or deficient *TPMT* activity accumulate toxic levels of the drug.
*   **NUDT15 Polymorphism:** Genetic variants in *NUDT15* have also been identified as strong mediators of thiopurine-induced toxicity. Testing for this variant is especially important in patients of Asian ancestry, in whom *TPMT* mutations are less common but thiopurine toxicity remains frequent.

#### Adverse Effects and Toxicity
Because these drugs target all rapidly proliferating cells, they cannot easily differentiate between normal and abnormal cells, resulting in a steep dose-response curve for toxicity.
*   **Hematological:** Severe myelosuppression (including [[leukopenia]], [[Drug Induced Thrombocytopenia\|thrombocytopenia]], and [[Definition and Classification of Anemia|anemia]]) is the most common dose-limiting toxicity.
*   **Immunosuppression:** Marked depletion of lymphocytes places patients at a highly increased risk for [[AIDS#Opportunistic Infections|opportunistic infections]] (fungal, bacterial, and viral).
*   **Hepatic:** Risk of severe [[Alcohol Toxicity|hepatotoxicity]] and hepatic damage, necessitating regular monitoring of liver enzymes.
*   **Gastrointestinal:** Nausea, vomiting, and mucosal inflammation (such as stomatitis).
*   **Black Box Warnings:** Certain agents, like Cladribine, carry strict FDA boxed warnings due to their potential to cause teratogenic effects (fetal harm) and provoke secondary [[Xeroderma Pigmentosum#Malignancies|malignancies]].

#### Mnemonic for Purine Antagonists
To remember the major drugs in this class, use the mnemonic **"A 6-Thief Purloined My Clad Flute"**:
*   **A** - Azathioprine
*   **6-Thi** - 6-Thioguanine
*   **Pur** - Purine antagonists
*   **M** - 6-Mercaptopurine
*   **Clad** - Cladribine
*   **Flu** - Fludarabine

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
