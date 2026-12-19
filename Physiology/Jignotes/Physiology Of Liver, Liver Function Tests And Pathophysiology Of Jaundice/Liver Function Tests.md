---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Liver, Liver Function Tests And Pathophysiology Of Jaundice
up: 647
---

# Liver Function Tests

Because of the multiplicity and complexity of liver functions, a single clinical test cannot establish a disturbance in overall liver function. A battery of Liver Function Tests (LFTs) is therefore employed for accurate diagnosis, to assess the severity of damage, to judge disease prognosis, and to evaluate therapeutic efficacy. 

These tests are primarily aimed at assessing whether [[Bilirubin Metabolism|hepatocytes]] or cholangiocytes have been injured or are dysfunctional, determining whether bile excretion has been interrupted, and monitoring responses to therapy or rejection reactions following a liver transplantation. It is important to note that not all tests within a standard LFT panel directly measure liver function. Clinically, the most common tests of true synthetic function are the measurement of [[Albumin\|serum albumin]] and the [[Abnormalities of Coagulation\|prothrombin time]], which assesses the production of [[clotting factors]]. 

> [!warning] Diagram Alert
> Algorithmic approach to interpreting liver function tests and diagnosing jaundice

*Mnemonic to remember the categories of LFTs:* **BEMIA** (**B**ile excretion, **E**nzymes, **M**etabolism, **I**mmunologic, **A**ncillary).

### 1. Tests for Manufacture and Excretion of Bile
These tests evaluate the liver's ability to process and excrete bile pigments and salts. Measurement of [[bilirubin]] in the circulation or in urine provides vital insight into liver function.
*   **Serum Bilirubin:** The normal range in serum is 0.2–0.8 mg/dL. Levels are increased in hepatocellular disease, [[Post-Hepatic Jaundice|obstructive jaundice]], hemolytic disease, and Gilbert disease.
*   **Bile Pigment Derivatives:** Includes the measurement of urobilinogen and stercobilinogen in both feces and urine.
*   **Bile Acids/Salts:** Analyzed to check biliary excretory function.

### 2. Serum Enzyme Assays
Levels of specific intracellular enzymes in the blood serve as markers for hepatocyte damage or biliary obstruction.
*   **Transaminases (Aminotransferases):** Include [[Aspartate transaminase]] (AST) and [[Alanine transaminase]] (ALT).
*   **Markers of Cholestasis:** [[Alkaline phosphatase]] and γ-Glutamyl transpeptidase (GGT) are prominently elevated in obstructive pathologies.
*   **Other Enzymes:** Includes 5′-Nucleotidase, [[Lactate dehydrogenase]] (LDH), and Choline esterase.

### 3. Tests for Metabolic Functions
These tests assess the liver's crucial synthetic and metabolic roles regarding proteins, lipids, and carbohydrates.

*   **Amino Acid and Plasma Protein Metabolism:**
    *   **Serum Proteins:** Includes [[albumin]] and [[immunoglobulins]]; albumin levels are characteristically decreased in chronic and diffuse [[Chronic Liver Disease|liver disease]].
    *   **Clotting Factors:** The synthesis of clotting factors is reflected via the prothrombin time.
    *   **Serum Ammonia:** The normal range is 19–60 µg/dL. Levels are elevated in acute fulminant hepatitis, cirrhosis, and hepatic encephalopathy.
    *   **Aminoaciduria:** An abnormal presence of amino acids in urine can be observed in fulminant hepatitis.

*   **Lipid and Lipoprotein Metabolism:**
    *   **Blood Lipids:** Evaluates total serum cholesterol (normally < 200 mg/dL), [[triglycerides]] (normally < 150 mg/dL), and various lipoprotein fractions.
    *   Lipid levels are typically increased in cholestasis and decreased in acute/chronic diffuse liver disease and [[Immunization during illness#Malnutrition|malnutrition]].

*   **Carbohydrate Metabolism:**
    *   Involves measuring **Blood glucose** and performing a [[Glucose Tolerance Tests|Glucose Tolerance Test]] (GTT).
    *   Values are often decreased in hepatic necrosis due to impaired [[gluconeogenesis]] and glycogen storage.

### 4. Immunologic Tests
These are specialized investigations used to identify specific autoimmune or infectious etiologies of liver disease.
*   **Nonspecific Immunologic Reactions:**
    *   Smooth muscle antibody: Often found in hepatic necrosis.
    *   Mitochondrial antibody: A hallmark finding in [[primary biliary cirrhosis]].
    *   Antinuclear antibody (ANA) and **LE cell test**: Characteristically seen in chronic active hepatitis.
*   **Antibodies to Specific Etiologic Agents:**
    *   Antibodies and antigens related to [[hepatitis B]] (e.g., HBsAg, HBc, HBeAg) are used to diagnose Hepatitis B infections.
    *   Amoeba antibodies are assessed for diagnosing an [[amoebic liver abscess]].

### 5. Ancillary Diagnostic Tests
When laboratory values require structural context, imaging and biopsies are utilized.
*   **Ultrasound Examination:** Helpful for diagnosing cholestasis of various etiologies, identifying Space-occupying lesions (SOLs), and guiding a [[liver biopsy]] or Fine Needle Aspiration Cytology (FNAC).
*   **FNAC and/or Percutaneous Liver Biopsy:** Used for diagnosing unknown causes of hepatocellular disease, hepatomegaly, splenomegaly, long-standing hepatitis, pyrexia of unknown origin (PUO), and SOLs within the liver.

### Summary Table of Key Liver Function Tests

| Test Category | Specific Marker | Clinical Significance |
| :--- | :--- | :--- |
| **Bile Excretion** | [[Bilirubin\|Serum bilirubin]] (0.2–0.8 mg/dL) | Increased in hepatocellular disease, obstructive jaundice, hemolytic disease, and Gilbert disease. |
| **Serum Enzymes** | Transaminases (AST/ALT) | General markers of acute hepatocyte injury and inflammation. |
| **Serum Enzymes** | Alkaline phosphatase, GGT | Elevated prominently in cholestasis and biliary obstruction. |
| **Metabolic (Protein)** | Serum albumin, Prothrombin time | Indicates the true synthetic capacity of the liver; impaired in chronic liver disease. |
| **Metabolic (Toxin)** | Serum ammonia (19–60 µg/dL) | Increased in cirrhosis, hepatic encephalopathy, and acute fulminant hepatitis. |
| **Immunologic** | Mitochondrial antibody | Specific diagnostic marker for primary biliary cirrhosis. |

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
