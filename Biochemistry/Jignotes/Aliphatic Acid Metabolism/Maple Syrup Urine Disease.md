---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 508
---

# Maple Syrup Urine Disease

### Maple Syrup Urine Disease (MSUD)

Maple Syrup Urine Disease (also known as Branched-chain ketonuria) is a rare, autosomal recessive [[Inborn errors of metabolism|inborn error of metabolism]] affecting the catabolic pathway of branched-chain amino acids (BCAAs). The disease gets its name from the characteristic sweet, burnt sugar or maple syrup-like odor of the patient's urine, [[sweat]], and cerumen. 

#### Biochemical Defect
The fundamental biochemical defect in Maple Syrup Urine Disease is a deficiency or absence of the Branched-chain alpha-keto acid dehydrogenase complex (BCKDC). 

*   **Normal Pathway:** Under normal conditions, the branched-chain amino acids undergo transamination to form their respective alpha-keto acids. These keto acids are then oxidatively decarboxylated by the Branched-chain alpha-keto acid dehydrogenase complex to eventually form Acetyl-CoA and Succinyl-CoA.
*   **Pathological Block:** Due to the enzyme complex deficiency, the oxidative decarboxylation step is blocked. 
*   **Consequence:** This blockage leads to the massive toxic accumulation of branched-chain amino acids and their corresponding alpha-keto acids and alpha-hydroxy acids in the [[blood]], [[cerebrospinal fluid]], and urine.

> [!warning] Diagram Alert
> flowchart showing the metabolic block in the degradation of branched chain amino acids leucine isoleucine and valine and the accumulation of their respective alpha keto acids

> **Mnemonic for Branched-Chain Amino Acids:** 
> **"I Love Vanilla"** 
> *   **I** = [[Isoleucine]]
> *   **L** = [[Leucine]] (The principal culprit for neurotoxicity)
> *   **V** = [[Valine]]

#### Enzyme Complex Components and MSUD Types
The Branched-chain alpha-keto acid dehydrogenase complex is a multi-enzyme complex similar to Pyruvate dehydrogenase. It relies on multiple coenzymes, including Thiamine pyrophosphate (TPP), FAD, and Lipoamide. Genetic mutations in different subunits of this complex give rise to specific variants of Maple Syrup Urine Disease.

| Gene Component | Subunit Function | Associated MSUD Variant |
| :--- | :--- | :--- |
| **E1Î±** | Branched Chain alpha-Ketoacid decarboxylase (contains TPP) | **Type IA MSUD** |
| **E1Î²** | Branched Chain alpha-Ketoacid decarboxylase | **Type IB MSUD** |
| **E2** | Dihydrolipoyl Transacylase (contains Lipoamide) | **Type II MSUD** |
| **E3** | Dihydrolipomide Dehydrogenase (contains FAD) | **Type III MSUD** |

#### Clinical Features
Symptoms typically manifest within the first week of extrauterine life once protein feedings begin. The accumulation of Leucine and its derivatives is highly toxic to the [[central nervous system]].

*   **Early Signs (Neonatal Period):** 
    *   Poor feeding, lethargy, and vomiting.
    *   Characteristic maple syrup/burnt sugar odor in the urine, sweat, and cerumen (earwax).
*   **Neurological Manifestations:**
    *   Alternating bouts of hypertonia and flaccidity.
    *   Repetitive movements of the extremities (described as "boxing and bicycling" movements).
    *   [[Seizures|Convulsions]], leading to [[coma]].
*   **Systemic Complications:** 
    *   Severe, potentially fatal [[Metabolic Acidosis|ketoacidosis]] and dehydration.
    *   If untreated, extensive brain damage leads to severe [[Somatotropes|intellectual disability]] and death within the first year of life.

#### Laboratory Diagnosis
Early diagnosis is essential to prevent irreversible brain damage and early mortality. 

*   **Amino Acid Profiling (Blood & Urine):** 
    *   Marked elevation of Leucine, Isoleucine, and Valine.
    *   Presence of **Alloisoleucine** in the plasma (a stereoisomer of isoleucine that is not normally found in blood and is highly pathognomonic for MSUD).
*   **Screening Tests:**
    *   **Tandem Mass Spectrometry (MS/MS):** The gold standard for newborn screening to detect elevated BCAAs.
    *   **Di Nitro Phenyl Hydrazine test (DNPH Test):** Positive due to high levels of excreted alpha-keto acids.
    *   **Rothera's Test:** Positive. *Diagnostic pearl: Unlike typical ketoacidosis, the urine in MSUD will remain positive for Rothera's test even after the urine is boiled and cooled.*
*   **Confirmatory Testing:** 
    *   Enzyme activity analysis in cultured [[Scleroderma|fibroblasts]] or [[Functions of Blood\|leukocytes]].

#### Treatment and Management
Management relies on stringent, lifelong dietary modification and acute crisis intervention.

*   **Dietary Restriction:** Immediate replacement of dietary protein with a synthetic amino acid mixture that completely lacks or severely restricts Leucine, Isoleucine, and Valine. 
*   **[[Vitamin B1|Thiamine]] Supplementation:** High doses of Thiamine are administered, which can be highly effective for the Intermittent branched-chain ketonuria variant (a milder, thiamine-responsive form of MSUD). 
*   **Acute Crisis Management:** Intravenous fluids and glucose to reverse the catabolic state, suppress protein breakdown, and correct metabolic acidosis. 
*   **Surgical Options:** Liver transplantation has been successfully utilized in severe, refractory cases.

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
