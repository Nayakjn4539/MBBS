---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 569
---
# Crigler-Najjar Syndrome

Crigler-Najjar Syndrome is a rare, autosomal recessive disorder of heme catabolism and [[bilirubin metabolism]] characterized by severe unconjugated hyperbilirubinemia. It is caused by a genetic defect in the liver leading to an inability to conjugate and excrete [[bilirubin]].

#### Pathophysiology and Genetics
*   **Genetic Defect:** Caused by mutations in the UGT1A1 gene located on chromosome 2.
*   **Enzyme Deficiency:** Results in the deficiency or complete absence of the enzyme UDP-glucuronosyltransferase (also known as bilirubin-UDP glucuronyl transferase).
*   **Mechanism:** Normally, this enzyme catalyzes the transfer of [[glucuronic acid]] to lipid-soluble unconjugated bilirubin to form water-soluble [[Conjugated Billirubin#Conjugated Bilirubin|conjugated bilirubin]] (bilirubin diglucuronide). 
*   **Consequence:** The metabolic block leads to a massive accumulation of unconjugated bilirubin in the blood. Because unconjugated bilirubin is highly lipid-soluble, it crosses the poorly developed Blood-Brain Barrier in infants, depositing in the [[basal ganglia]] and brainstem, causing a toxic [[Urea Cycle\|encephalopathy]] known as [[Pre-Hepatic Jaundice\|kernicterus]].

> [!warning] Diagram Alert
> flowchart showing the block in bilirubin conjugation at the UDP-glucuronosyltransferase step leading to unconjugated hyperbilirubinemia

#### Classification: Type I vs. Type II
The syndrome is classified into two distinct types based on the severity of the enzyme deficiency and the clinical response to phenobarbital.

| Feature | Type I Crigler-Najjar Syndrome | Type II Crigler-Najjar Syndrome (Arias Syndrome) |
| :--- | :--- | :--- |
| **Enzyme Activity** | Complete absence (or only traces) of UDP-glucuronosyltransferase | Partial deficiency (some retained enzyme activity) |
| **Total Serum Bilirubin** | 18–45 mg/dL (Usually > 20 mg/dL) | 6–25 mg/dL (Usually < 20 mg/dL) |
| **Bilirubin Fractions** | >90% unconjugated bilirubin | Largest fraction is monoconjugates |
| **Response to Phenobarbital** | No beneficial effect | Decreases bilirubin by > 25% |
| **Bile Characteristics** | Pale or colorless | Pigmented (normal dark color) |
| **Risk of Kernicterus** | Usual / Very High | Rare |
| **Onset of Jaundice** | Within the first 24 hours of life | Later onset, milder progression |
| **Prognosis** | Often fatal within the first 15 months to 2 years of life without a liver transplant | More benign; compatible with prolonged survival into adulthood |

#### Clinical Features
*   **Neonatal Jaundice:** Intense, persistent yellowing of the skin and sclerae presenting very early in life.
*   **Neurological Manifestations (Kernicterus):** 
    *   Lethargy, hypotonia, and poor feeding.
    *   Progresses to severe central nervous system damage: spasticity, rigidity, seizures, choreoathetosis, hearing loss, and respiratory difficulty.
*   **Normal Liver Function:** Routine [[liver function tests]] (AST, ALT, and Alkaline Phosphatase) are completely normal, distinguishing it from hepatocellular jaundice or [[Post-Hepatic Jaundice\|obstructive jaundice]]. 
*   **Absence of Hemolysis:** It is a non-hemolytic [[jaundice]]; thus, markers of hemolytic anemia are absent.

#### Diagnosis
*   **Blood Tests:** Markedly elevated unconjugated bilirubin with normal conjugated bilirubin (direct bilirubin) and normal liver enzymes.
*   **Urine and Feces:** Absence of bilirubin in urine (since unconjugated bilirubin is not water-soluble and cannot be excreted by kidneys). Urobilinogen levels are severely decreased or absent in Type I, leading to pale feces.
*   **Phenobarbital Trial:** Used to differentiate Type I from Type II. Phenobarbital induces the synthesis of UDP-glucuronosyltransferase. A significant drop in serum bilirubin indicates Type II.
*   **Genetic Testing:** Definitive diagnosis via mutational analysis of the UGT1A1 gene.

#### Management and Treatment
1.  **Phototherapy:** 
    *   Exposure to blue light (440 nm wavelength) isomerizes the toxic, insoluble unconjugated bilirubin into more soluble isomers (e.g., lumirubin).
    *   These photoisomers can be excreted in the bile and urine without requiring conjugation.
    *   Particularly useful for temporizing Type I patients.
2.  **Pharmacotherapy:**
    *   **Phenobarbital:** Highly effective for Type II patients by inducing residual UDP-glucuronosyltransferase activity. 
3.  **Exchange Transfusion:** 
    *   Requires emergent use in neonates with dangerously high bilirubin levels to acutely prevent kernicterus.
4.  **Surgical:**
    *   **Liver transplantation:** The only definitive cure for Type I Crigler-Najjar Syndrome to prevent fatal neurological damage.

***

**Exam Prep Mnemonic**
*To remember the difference between Type I and Type II:*
**Type ONE is DONE:** *Complete absence of enzyme, NO response to phenobarbital, often fatal.*
**Type TWO gives you a CLUE:** *Partial enzyme present, responds to phenobarbital (phenobarbital induces the "clue" to work).*

***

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
