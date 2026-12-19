---
status: pending
tags: []
subject: Biochemistry
topic: Nucleotides Chemistry And Metabolism
up: 712
---
# Pyrimidine

### Pyrimidines: Overview

Pyrimidines are nitrogen-containing heterocyclic aromatic rings that serve as the fundamental structural units of [[nucleic acids]] ([[DNA]] and RNA), coenzymes, and various metabolic regulators. Unlike purines which have a double-ring structure, pyrimidines consist of a single six-membered ring.

**Major Pyrimidine Bases:**
*   **Cytosine (C):** 2-oxy-4-aminopyrimidine. Found in both DNA and RNA.
*   **Uracil (U):** 2,4-dioxypyrimidine. Found exclusively in RNA.
*   **Thymine (T):** 2,4-dioxy-5-methylpyrimidine. Found exclusively in DNA.

**Nomenclature:**
| Base | Nucleoside (Ribose) | Nucleotide (Monophosphate) | Deoxyribonucleoside | Deoxyribonucleotide |
| :--- | :--- | :--- | :--- | :--- |
| **Cytosine** | Cytidine | Cytidine monophosphate (CMP) | Deoxycytidine | dCMP |
| **Uracil** | Uridine | Uridine monophosphate (UMP) | Deoxyuridine | dUMP |
| **Thymine** | - | - | Deoxythymidine | dTMP |

---

### De Novo Biosynthesis of Pyrimidine Nucleotides

Unlike purine synthesis where the ring is built directly on a ribose-5-phosphate foundation, the pyrimidine ring is synthesized first as a free base and then subsequently attached to ribose-5-phosphate (donated by PRPP).

**Site of Synthesis:**
*   **Organ:** Mainly occurs in the Liver.
*   **Subcellular location:** Mostly in the [[Cytoplasm]], with one specific step occurring in the [[Mitochondria]].

**Precursors of the Pyrimidine Ring:**
1.  **[[Glutamine]]** (Amide nitrogen): Provides N3.
2.  **[[Carbon Dioxide Transport in Blood|Carbon dioxide]] / HCO3â»:** Provides C2.
3.  **Aspartate / [[Aspartic acid]]:** Furnishes C4, C5, C6, and N1.

> **Mnemonic for Pyrimidine Ring Precursors:** 
> **"CAD"** (like the CAD multifunctional enzyme complex) -> **C**O2, **A**spartate, **D**onor of amide (Glutamine).

> [!warning] Diagram Alert
> Diagram showing the sources of individual carbon and nitrogen atoms in the pyrimidine ring structure, highlighting the contributions from glutamine, aspartate, and CO2.

#### Steps of Biosynthesis

1. **Synthesis of Carbamoyl Phosphate (Committed Step):**
   Glutamine, [[Adenosine Triphosphate|ATP]], and CO2 condense to form Carbamoyl phosphate. 
   *   *Enzyme:* Carbamoyl phosphate synthetase II (CPS II).
   *   *Location:* Cytoplasm.

2. **Formation of Carbamoyl Aspartate:**
   Carbamoyl phosphate condenses with Aspartate to form Carbamoyl aspartate.
   *   *Enzyme:* Aspartate transcarbamoylase (ATCase).

3. **Ring Closure:**
   Carbamoyl aspartate undergoes dehydration and ring closure to form Dihydroorotate.
   *   *Enzyme:* Dihydroorotase.
   *   *Note:* In eukaryotes, the first three enzymes (CPS II, ATCase, and Dihydroorotase) are located on a single multifunctional polypeptide called the **CAD complex**.

4. **Oxidation to Orotate (The ONLY Mitochondrial Step):**
   Dihydroorotate is oxidized to Orotate (or Orotic acid). 
   *   *Enzyme:* Dihydroorotate dehydrogenase.
   *   *Location:* Inner mitochondrial membrane. Uses NAD+ as an electron acceptor.

5. **Addition of Ribose-5-Phosphate:**
   Orotate reacts with 5-phosphoribosyl-1-pyrophosphate (PRPP) to form Orotidine monophosphate (OMP).
   *   *Enzyme:* Orotate phosphoribosyltransferase (OPRTase).

6. **Decarboxylation to UMP (First Pyrimidine Nucleotide):**
   OMP is decarboxylated to form Uridine monophosphate (UMP).
   *   *Enzyme:* OMP decarboxylase.
   *   *Note:* Enzymes 5 and 6 (OPRTase and OMP decarboxylase) are present on a single bifunctional protein known as **UMP synthase**.

> [!warning] Diagram Alert
> Flowchart of the de novo pyrimidine biosynthesis pathway, starting from Glutamine + CO2 down to the formation of UMP, CTP, and dTMP, highlighting the regulated steps and respective enzymes.

#### Formation of Other Pyrimidine Nucleotides
*   **Synthesis of CTP:** UMP is sequentially phosphorylated by kinases to UDP and then UTP. UTP is aminated by accepting an amino group from Glutamine (with ATP consumption) to form Cytidine triphosphate (CTP). 
    *   *Enzyme:* CTP synthetase.
*   **Synthesis of dTMP:** 
    1. UDP is reduced to dUDP by Ribonucleotide reductase (requires Thioredoxin).
    2. dUDP is converted to dUMP.
    3. dUMP is methylated to Deoxythymidine monophosphate (dTMP) using N5,N10-methylene tetrahydrofolate as the methyl donor.
    *   *Enzyme:* Thymidylate synthase. 
    *   *Note:* This is the *only* reaction in pyrimidine synthesis that requires a Tetrahydrofolate derivative.

---

### Regulation of Pyrimidine Biosynthesis

| Organism/System | Regulated Enzyme | Allosteric Activator | Allosteric Inhibitor |
| :--- | :--- | :--- | :--- |
| **Mammals** | Carbamoyl phosphate synthetase II (CPS II) | PRPP, ATP | UTP |
| **Prokaryotes (Bacteria)** | Aspartate transcarbamoylase (ATCase) | ATP | CTP |

*Important Comparison:* 
*   **CPS I** is found in the mitochondria, participates in the [[Urea cycle]], uses [[Ammonia]] as a nitrogen source, and requires N-acetylglutamate as an activator.
*   **CPS II** is found in the cytosol, participates in Pyrimidine biosynthesis, uses Glutamine as a nitrogen source, and does not require N-acetylglutamate.

---

### Pyrimidine Salvage Pathway

Pyrimidines can be salvaged from the degradation of nucleic acids to avoid the energy-expensive *de novo* synthesis, though this pathway is less clinically significant than the purine salvage pathway.
*   **Enzyme:** Pyrimidine phosphoribosyltransferase.
*   **Mechanism:** Uses PRPP to convert free pyrimidine bases directly into their corresponding nucleoside 5'-monophosphates.

---

### Catabolism of Pyrimidine Nucleotides

Unlike purine catabolism which yields sparingly soluble [[Uric Acid Synthesis Inhibitors|uric acid]], the pyrimidine ring is cleaved and degraded into **highly water-soluble products**. Consequently, pyrimidine overproduction rarely leads to crystal deposition diseases (like gout).
*   **Cytosine and Uracil** are degraded into **Beta-alanine**, CO2, and Ammonia. 
    *   *Note:* Beta-alanine can be used to synthesize Carnosine, Anserine, or Coenzyme A.
*   **Thymine** is degraded into **Beta-aminoisobutyrate**, CO2, and Ammonia.
    *   *Note:* Beta-aminoisobutyrate excretion is increased in conditions with high cell turnover (e.g., [[Leukemia]], severe radiation exposure).

---

### Clinical Correlations & Metabolic Disorders

#### 1. Hereditary Orotic Aciduria
A rare autosomal recessive disorder caused by a defect in the *de novo* pyrimidine synthesis pathway.
*   **Biochemical Defect:** Deficiency of **UMP synthase** (either Orotate phosphoribosyltransferase, OMP decarboxylase, or both).
*   **Pathophysiology:** Inability to synthesize pyrimidine nucleotides leads to inhibition of DNA and RNA synthesis. Lack of feedback inhibition by UTP causes massive overproduction of Orotic acid.
*   **Clinical Features:**
    *   Severe [[Megaloblastic anemia]] (unresponsive to [[Vitamin B12]] or [[Folic Acid|Folic acid]] administration).
    *   Growth retardation / Failure to thrive.
    *   Excretion of Orotic acid crystals in the urine (can cause urinary tract obstruction).
    *   Normal blood ammonia levels.
*   **Treatment:** Dietary administration of **Uridine** or Cytidine. Uridine is salvaged to UMP, bypassing the metabolic block. This restores nucleotide pools and provides UTP for the feedback inhibition of CPS II, drastically reducing orotic acid production.

#### 2. Secondary Orotic Aciduria (OTC Deficiency)
Orotic aciduria can also be seen in Ornithine transcarbamoylase deficiency (an Urea cycle disorder).
*   **Pathophysiology:** Defective OTC causes mitochondrial Carbamoyl phosphate to accumulate and spill over into the cytoplasm. There, it enters the pyrimidine synthesis pathway, leading to an overproduction of Orotic acid.
*   **Differentiating Feature:** OTC deficiency presents with severe **[[Hyperammonemia]]** and encephalopathy, whereas hereditary orotic aciduria has normal ammonia levels.

---

### Pharmacological Inhibitors (Antimetabolites)

Several chemotherapeutic agents target the pyrimidine synthesis pathway to arrest rapid cellular proliferation in cancers or infections:
1.  **[[5-Fluorouracil]] (5-FU):** A pyrimidine analog that binds to and covalently (irreversibly) inactivates **Thymidylate synthase** (suicide inhibition). It halts dTMP synthesis, blocking DNA replication.
2.  **[[Methotrexate]] / Aminopterin:** Folic acid analogs that competitively inhibit **Dihydrofolate reductase** (DHFR). They prevent the regeneration of Tetrahydrofolate, thereby starving Thymidylate synthase of its methyl donor (N5,N10-methylene THF) and arresting pyrimidine (and purine) synthesis.
3.  **Leflunomide:** An immunosuppressant used in[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]] that inhibits **Dihydroorotate dehydrogenase**, depriving hyperactive T-cells of pyrimidine nucleotides.
4.  **Hydroxyurea:** Inhibits **Ribonucleotide reductase**, preventing the conversion of ribonucleotides to deoxyribonucleotides, thereby halting DNA synthesis.
5.  **Cytosine Arabinoside (Ara-C):** A nucleoside analog where ribose is replaced by arabinose; it is incorporated into DNA and halts chain elongation (used in leukemias).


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
