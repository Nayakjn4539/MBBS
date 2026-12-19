---
status: pending
tags: []
subject: Biochemistry
topic: Inherited Metabolic Disorders
up: 539
---
# Prenatal Diagnostic Tests or Methods of Inherited Metabolic Disease Detection

### Indications for Prenatal Genetic Evaluation
Before initiating specialized tests, specific clinical criteria mandate the need for a targeted prenatal evaluation. Common medical indications for referral to a genetic counselor or for advanced diagnostic testing include:
*   **Advanced maternal age** (greater than 35 years).
*   Positive maternal serum screening or ultrasound anomalies.
*   Previous pregnancy with a chromosomal disorder or birth defect.
*   Family history of a known Mendelian disorder or mental retardation.
*   High-risk ethnic background requiring carrier screening, or parental consanguinity.

### I. Non-Invasive Prenatal Screening Methods
Screening tests do not provide a definitive diagnosis but act to identify at-risk pregnancies that require further invasive diagnostic procedures. 

#### 1. Fetal Ultrasound (Sonography)
*   Serves as the main diagnostic tool for the initial prenatal detection of congenital disorders.
*   Routinely offered to all pregnant women, ideally performed between 18–23 weeks of gestation.
*   **First Trimester:** Measurement of nuchal translucency (NT) combined with biochemical markers helps assess the risk for chromosomal anomalies.

#### 2. Maternal Serum Screening
Maternal serum screening relies on specific biochemical markers secreted by the fetus, yolk sac, or placenta into the maternal circulation to detect risks of [[neural tube defects]] (NTDs) and chromosomal aneuploidy like [[Down syndrome]] or Trisomy 18.

*   **First-Trimester Screening:** Combines ultrasound nuchal translucency with maternal serum levels of free beta [[human chorionic gonadotropin]] (hCG) and pregnancy-associated plasma protein-A (PAPP-A).
*   **Second-Trimester Triple Screen (14–18 weeks):** Evaluates [[Alpha Fetoprotein|alpha-fetoprotein]] (AFP), total human chorionic gonadotropin (hCG), and unconjugated estriol (uE3).
*   **The Quadruple Test (Quad Screen):** Adds a fourth marker, dimeric inhibin A (DIA), improving the detection rate of Down syndrome to 85%. 

**Interpretation of Key Markers:**
*   **Alpha-fetoprotein (AFP):** Produced by the fetal liver and yolk sac. Levels are highly elevated in open neural tube defects and significantly decreased in chromosomal aneuploidy. 
*   **Human chorionic gonadotropin (hCG):** Elevated markedly (about twice normal) in second-trimester [[Chromosomal Abnormalities|Trisomy 21]] pregnancies.
*   **Dimeric inhibin A (DIA):** A glycoprotein produced by the placenta. Persistently elevated in Down syndrome throughout the second trimester.

> **Mnemonic for Quadruple Screen Markers:**
> **A**ll **H**ave **U**nderstood **I**nheritance
> **A** = **A**lpha-fetoprotein (AFP)
> **H** = **H**uman chorionic gonadotropin (hCG)
> **U** = **U**nconjugated estriol (uE3)
> **I** = **I**nhibin A (DIA)

---

### II. Invasive Fetal Tissue Sampling Techniques
Definitive diagnosis of inherited metabolic disorders requires the collection of fetal cells for biochemical or genetic analysis. 

| **Procedure** | **Source Material** | **Timing / Application** |
| :--- | :--- | :--- |
| **Chorionic Villus Sampling (CVS)** | Trophoblasts (Chorionic villi) | Allows very early detection (<10 weeks of gestation). Ideal for rapid DNA analysis or direct enzyme assays. |
| **[[Amniotic Fluid\|Amniocentesis]]** | Cultured amniocytes and [[amniotic fluid]] | Usually performed in the second trimester. Useful for enzymatic assays of cultured cells or detecting acetylcholinesterase (elevated in open NTDs). |
| **Percutaneous Umbilical Blood Sampling (PUBS)** | Fetal erythrocytes / [[White Blood Cells\|Leukocytes]] | Late second-trimester procedure to directly obtain fetal blood. |
| **Preimplantation Testing** | Blastomere | In vitro fertilization settings; analyzes single cells prior to uterine implantation. |

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step prenatal diagnosis workflow starting from maternal serum screening to invasive tissue sampling, and culminating in biochemical or molecular genetic testing

---

### III. Analytical Methods for Metabolic Disease Detection
Once fetal cells (like trophoblasts or amniocytes) are acquired, specific laboratory techniques are employed to find the missing gene product or the abnormal gene.

#### 1. Biochemical Genetics (Enzyme Assays)
Direct demonstration of a deficiency in the gene product (protein/enzyme) is an established diagnostic approach.
*   **In vitro Metabolic Studies:** Assays utilize cultured amniocytes or [[Scleroderma|fibroblasts]] to measure specific enzymatic reactions.
*   *Example 1 - [[Citrullinemia]] & [[Argininosuccinic aciduria]]:* Prenatal detection is carried out by measuring the incorporation of radioactive 14C from citrulline into [[arginine]] residues in newly synthesized proteins of cultured amniocytes.
*   *Example 2 - Cystinosis:* Diagnosed prenatally by pulse labeling cultured cells from chorionic villi with radioactive [35S]cysteine.
*   *Example 3 - [[Lysosomal storage diseases]]:* Diseases like [[Tay-Sachs disease]] or [[Gaucher disease]] can be diagnosed by assaying the missing specific lysosomal hydrolase (e.g., hexosaminidase A) from cultured fibroblasts or amniocytes.

#### 2. Molecular Diagnostics (DNA Analysis)
Direct demonstration of the specific gene mutation provides definitive confirmation. 
*   **[[Recombinant DNA technology and polymerase chain reaction|Polymerase Chain Reaction]] (PCR) & Q-RT-PCR:** Rapidly amplifies specific fetal DNA sequences to detect targeted mutations.
*   **Southern Blotting:** Used to detect large gene deletions or expansions (e.g., alpha-thalassemia or fragile X syndrome).
*   **[[Linkage Analysis]]:** Relies on tracking inherited DNA markers flanking the defective gene within a family.
*   **Mutation Analysis:** Direct DNA sequencing to find the exact nucleotide alteration.

#### 3. Cytogenomic Techniques
If a structural chromosomal defect is suspected as the cause of the metabolic/developmental derangement, cytogenetic visualization is used.
*   **Karyotyping:** G-banding visualizes large chromosomal aneuploidies.
*   **[[Fluorescence in situ Hybridization|Fluorescent In Situ Hybridization]] (FISH):** Utilizes fluorescent DNA probes to identify specific microdeletions or aneuploidies in interphase or metaphase cells.
*   **Array-Based Techniques:** High-resolution methods including the **Comparative Genomic Hybridization (CGH) array** and **Single Nucleotide Polymorphism (SNP) array** to identify copy number variations and small genetic disruptions.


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
