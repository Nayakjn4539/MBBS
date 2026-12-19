---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1264
Date: 2026-07-15
Time: 07:48
video link:
---

# 5-Fluorouracil

### Overview of 5-Fluorouracil (5-FU)

5-Fluorouracil (5-FU) is a widely used antineoplastic agent belonging to the antimetabolite class of anticancer drugs. Specifically, it acts as a pyrimidine antagonist that interferes with normal nucleic acid synthesis and cell replication, leading to [[apoptosis]] of rapidly dividing [[Molecualr Basis of Cancer|cancer cells]]. 

### Mechanism of Action

5-Fluorouracil is a prodrug that requires intracellular conversion into its active cytotoxic metabolites. Its destruction of cancer cells follows a multi-targeted approach:

1.  **Inhibition of DNA Synthesis:** 5-FU is converted to 5-fluorodeoxyuridine monophosphate (5-FdUMP). 5-FdUMP competes directly with deoxyuridine monophosphate (dUMP) for the active site of the enzyme thymidylate synthetase. This effectively blocks the conversion of dUMP to thymidylic acid (or thymidine monophosphate), starving the cell of an essential precursor necessary for [[DNA Replication|DNA synthesis]] and cell growth.
2.  **Incorporation into RNA:** 5-FU is also converted into 5-fluorouridine triphosphate (5-FUTP). 5-FUTP is mistakenly incorporated into newly synthesized RNA, which severely disrupts RNA processing and protein synthesis.
3.  **Incorporation into DNA:** Another metabolite, fluorodeoxyuridine triphosphate (FdUTP), can be directly incorporated into [[DNA]], further contributing to DNA strand breakage and cytotoxicity.

> [!warning] Diagram Alert
> mechanism of action of 5-fluorouracil inhibiting thymidylate synthetase and its incorporation into rna and dna

### Biochemical Modulation with Leucovorin

*   Leucovorin (also known as folinic acid or N5-formyl-tetrahydrofolate) is a form of reduced folate. 
*   When administered concurrently with 5-Fluorouracil, leucovorin acts as an exogenous folate source that stabilizes the ternary complex formed between 5-FdUMP and thymidylate synthetase.
*   This stabilization prolongs the inhibition of thymidylate synthetase, significantly enhancing the cytotoxic efficacy of 5-Fluorouracil against solid tumors.

### Pharmacokinetics

| Parameter | Clinical Features |
| :--- | :--- |
| **Absorption & Administration** | Administered via intravenous route due to severe gastrointestinal toxicity if given orally. Also formulated for topical administration. |
| **Distribution** | Penetrates widely into all tissues, including the [[central nervous system]] (CNS) and [[cerebrospinal fluid]]. |
| **Metabolism** | Rapidly metabolized primarily in the liver, [[Anantomical development of lungs\|lungs]], and kidneys. The major rate-limiting catabolic enzyme is dihydropyrimidine dehydrogenase (DPD). |
| **Elimination** | Converted ultimately to fluoro-Î²-alanine, which is excreted via the urine. Plasma half-life is very short (10 to 20 minutes). |

**Clinical Pearl regarding DPD:** Levels of dihydropyrimidine dehydrogenase vary among individuals. Patients with a genetic dihydropyrimidine dehydrogenase deficiency (DPD deficiency) cannot clear the drug properly, leading to life-threatening toxicities including severe pancytopenia, mucositis, and fulminant [[Epidemiology & control of acute diarrheal disease|diarrhea]].

### Therapeutic Uses

5-Fluorouracil is primarily employed in the treatment of slow-growing solid tumors. 

*   **Gastrointestinal Malignancies:** A cornerstone drug for [[colorectal carcinoma]], [[pancreatic carcinoma]], and gastric carcinoma.
    *   ***FOLFOX Regimen:*** Combination of 5-FU, leucovorin, and [[oxaliplatin]].
    *   ***FOLFIRINOX Regimen:*** Combination of 5-FU, leucovorin, oxaliplatin, and [[irinotecan]].
*   **Other Carcinomas:** Utilized for [[breast carcinoma]] and ovarian carcinoma.
*   **Topical Uses:** Effectively treats superficial basal cell carcinoma and premalignant [[actinic keratosis]].
*   **Radiosensitization:** Enhances [[radiation therapy]] efficacy when administered concurrently, particularly for anal cancer, head and neck cancer, and [[Carcinoma of Cervix|cervical cancer]].

### Adverse Effects

The toxic profile of 5-Fluorouracil is highly dependent on the dosing schedule (bolus vs. continuous infusion).

*   **Hematological:** Myelosuppression is the major dose-limiting toxicity (more pronounced with bolus injections), leading to [[leukopenia]], [[Drug Induced Thrombocytopenia\|thrombocytopenia]], and [[Definition and Classification of Anemia|anemia]].
*   **Gastrointestinal:** Anorexia and nausea (early warning signs), progressing to severe stomatitis, mucosal ulcerations, and life-threatening diarrhea.
*   **Dermatological:** Hand-foot syndrome (characterized by erythema, desquamation, and intense pain of the palms and soles) is particularly prominent with continuous infusions. [[Alopecia Areata|Alopecia]], [[Atopic Dermatitis|dermatitis]], and [[Alopecia Areata#Nail Changes|nail changes]] also frequently occur.
*   **Cardiovascular:** Acute chest pain and myocardial ischemia resulting from coronary artery vasospasm can occur during or shortly after infusion.

> **Mnemonic for 5-FU toxicities: "5-FU"**
> **5** - **5**-FdUMP (active metabolite)
> **F** - **F**oot and hand syndrome / **F**olate enhances it (Leucovorin)
> **U** - **U**lcers (GI stomatitis / diarrhea) / **U**nexpected coronary vasospasms

### Related Pyrimidine Prodrugs

*   **Capecitabine:** An oral prodrug of 5-FU. It undergoes a three-step enzymatic conversion, with the final activation step mediated by thymidine phosphorylase. Because this enzyme is heavily expressed in many [[breast cancer]] and [[colorectal cancer]] cells, capecitabine offers targeted tumor cytotoxicity with higher rates of hand-foot syndrome but generally lower myelosuppression.
*   **Floxuridine (FUdR):** Converted directly to 5-FdUMP by thymidine kinase. Administered primarily via continuous hepatic artery infusion for the management of colon cancer metastases in the liver.
*   **[[Doxyfluridine]]:** A 2nd generation oral prodrug that evades rapid degradation by gut enzymes, converted to 5-FU by pyrimidine phosphorylase.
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

