---
status: pending
tags: []
subject: Biochemistry
topic: Clinical Enzymology
up: 140
---

# Gamma-glutamyl transferase

### Gamma-Glutamyl Transferase (GGT)

Gamma-Glutamyl Transferase (GGT), formerly known as gamma-glutamyl transpeptidase ($\gamma$-GT or G-GTP), is a critically important clinical [[Enzyme|enzyme]] primarily utilized as a biomarker for hepatobiliary disorders and alcohol abuse. 

#### Biochemical Function and Properties
*   **Enzymatic Action:** Catalyzes the transfer of a $\gamma$-glutamyl group from one peptide to another peptide or to an [[amino acid]].
*   **Metabolic Role:** 
    *   Essential for the synthesis and metabolism of [[glutathione]].
    *   Plays a key role in the active transport of amino acids across cell membranes via the [[Meister Cycle|Meister's cycle]] (also known as the gamma-glutamyl cycle).
*   **Isoenzymes:** Contains 11 distinct isoenzymes.

#### Tissue Distribution
GGT is widely distributed in the body, but its concentration varies significantly across different tissues:
*   **Highest Activity:** Kidneys.
*   **High Activity:** Liver (especially the biliary canaliculi), [[Anantomical development of lungs|lungs]], [[pancreas]], and [[prostate gland]].
*   **Low/Minor Activity:** [[Intestinal mucosa]], [[thyroid gland]], and [[spleen]].
*   **Absent:** Normal [[heart]] muscle contains virtually no GGT activity.

#### Normal Serum Reference Values
*   **Men:** 10 to 47 IU/L
*   **Women:** 7 to 30 IU/L

*(Note: Reference ranges may vary slightly by laboratory, with some sources citing a general range of 10-30 U/L.)*

---

### Clinical Significance and Diagnostic Applications

> [!warning] Diagram Alert
> Flowchart demonstrating the use of GGT to determine the tissue origin of elevated Alkaline Phosphatase (ALP) - contrasting hepatobiliary disease versus bone disease

#### 1. Indicator of Alcohol Abuse (Occult Alcoholism)
*   GGT is the most sensitive diagnostic marker for detecting alcoholism and alcoholic cirrhosis.
*   The serum GGT level increases even when other [[liver function tests]] (like [[Aspartate transaminase|AST]] or [[Alanine transaminase|ALT]]) are entirely within normal limits.
*   The elevation is directly proportional to the volume of alcohol intake.
*   **Prognostic value:** A sudden spike in GGT in chronic alcoholics strongly suggests a recent bout of heavy drinking. Conversely, levels rapidly decrease within a few days of alcohol abstinence, making it an excellent marker for monitoring compliance in alcohol rehabilitation.

#### 2. Marker for Hepatobiliary Disorders
*   GGT levels are markedly elevated in [[Post-Hepatic Jaundice|obstructive jaundice]] (due to cholestasis), cholangitis, and cholecystitis.
*   It is also elevated in both primary and secondary neoplasms of the liver (e.g., [[hepatocellular carcinoma]], metastatic liver cancer).
*   **Differentiating the source of Elevated [[Alkaline Phosphatase]] (ALP):** Because ALP can be elevated in both liver and bone diseases, GGT is used as a discriminative test. 
    *   **High ALP + High GGT** = Liver/Biliary origin.
    *   **High ALP + Normal GGT** = Bone origin (e.g., [[Paget's Disease of Bone|Paget's disease]], [[osteomalacia]], growing children).

#### 3. Drug-Induced Enzyme Induction
*   GGT is an inducible enzyme. Serum levels are frequently elevated in epileptic patients undergoing chronic drug therapy with [[anticonvulsants]] (e.g., phenytoin, phenobarbital). This elevation is a result of [[Gamma-glutamyl transferase|enzyme induction]] rather than direct liver damage.

#### 4. Other Conditions
*   **Pancreatic Diseases:** Moderate to high increases are seen in [[acute pancreatitis]] and [[pancreatic carcinoma]].
*   **Infective Hepatitis:** Shows moderate increases.
*   **Prostate Disease:** Elevated in prostate cancers.

---

### Comparison of GGT with Other Liver Enzymes

| Clinical Condition | GGT Level | Alkaline Phosphatase (ALP) | AST / ALT |
| :--- | :--- | :--- | :--- |
| **[[Alcoholic Liver Disease]]** | **Markedly Increased** | Normal to mildly increased | Moderately increased (AST > ALT) |
| **Obstructive Jaundice** | **Markedly Increased** | **Markedly Increased** | Mildly increased |
| **Viral Hepatitis** | Moderately Increased | Mildly increased | **Markedly Increased** |
| **Bone Disease** | **Normal** | **Markedly Increased** | Normal |
| **Anticonvulsant Therapy** | Moderately Increased | Normal | Normal |

> **Mnemonic to remember GGT's primary uses:**
> **G** - **G**allbladder / Biliary obstruction (differentiates ALP)
> **G** - **G**uzzling alcohol (sensitive marker for alcoholism)
> **T** - **T**ablets (induced by anticonvulsant medications)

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
